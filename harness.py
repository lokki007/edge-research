"""
harness.py — autoresearch-skill-pack-v1 (generation 2, exp-04)

Mutations vs exp-02 harness (defect patches the exp-03 independent judge caught):

  1. **Bundle self-containment (defect #3).** The harness now accepts a
     `--scenarios-path` argument. Default probes `ROOT/evals/scenarios.md`
     first, then `ROOT/scenarios.md`. This lets a judge (or any external
     caller) run the harness from inside `judge-bundle/` with scenarios
     shipped at the bundle root, or from the canonical location with
     scenarios under `evals/`.

  2. **Immutable-router contract (defect #4).** New `live_router_pin`
     function: if the candidate router path lives under the live skill
     tree (`AppData/Local/hermes/profiles/coder/skills/...`), the
     harness refuses to run unless `--allow-live-router` is also passed.
     This prevents sub-agents (judge, parallel worker) from accidentally
     mutating the live router on disk during a run. The recommended
     workflow: copy the router to a worktree-isolated path (e.g.
     `autoresearch-skill-pack-v1/branches/exp-NN/SKILL.md`) and pass that
     as the candidate.

The preflight gate, structural rules, schema, and ledger columns are
unchanged from exp-02.

Schema columns added in exp-02 (unchanged):
  - preflight_hash   : sha256 of the preflight.md the agent produced
  - classified_as    : extracted from preflight.md
  - preflight_ok     : "true" if all 4 checks passed, else "false"

Usage:
    # canonical run from autoresearch-skill-pack-v1/:
    python harness.py --candidate branches/exp-NN/SKILL.md \
        --preflight runs/exp-NN/preflight.md \
        --experiment exp-NN --description "..."

    # judge-bundle run from inside judge-bundle/:
    python harness.py --candidate SKILL-router.md \
        --preflight example-preflight.md \
        --scenarios-path scenarios.md \
        --experiment exp-NN-judge --description "..."
"""
import argparse, json, hashlib, pathlib, datetime, csv, os, sys, re

ROOT = pathlib.Path(__file__).resolve().parent
SKILL_ROOT = pathlib.Path(
    r"C:\Users\the author\AppData\Local\hermes\profiles\coder\skills\research"
)
LIVE_TREE_MARKER = pathlib.Path(
    r"C:\Users\the author\AppData\Local\hermes\profiles\coder\skills"
)

SCHEMA = [
    "generation", "experiment", "baseline_kind", "harness_hash",
    "artifact_hash", "primary_score", "max_score", "blocking_failures",
    "worst_case_delta", "per_case_scores", "status", "duration_s",
    "calls", "tokens", "cost_usd", "preflight_hash", "classified_as",
    "preflight_ok", "description",
]

ROUTER_MAX_CHARS = 10000
ROUTER_MAX_LINES = 100


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_dir(p):
    h = hashlib.sha256()
    n = 0
    for dp, _, fns in os.walk(p):
        for f in sorted(fns):
            full = os.path.join(dp, f)
            h.update(os.path.relpath(full, p).encode())
            h.update(open(full, "rb").read())
            n += 1
    return h.hexdigest(), n


def resolve_senarios_path(explicit_path: str) -> pathlib.Path:
    """Defect #3 fix: scenarios path is configurable.

    Resolution order:
      1. --scenarios-path if explicitly passed and exists
      2. ROOT/evals/scenarios.md (canonical location)
      3. ROOT/scenarios.md (judge-bundle ships here)

    Raises FileNotFoundError if none resolve.
    """
    if explicit_path:
        p = pathlib.Path(explicit_path).resolve()
        if p.exists():
            return p
        # Try as relative to ROOT.
        rel = (ROOT / explicit_path).resolve()
        if rel.exists():
            return rel
    candidates = [
        ROOT / "evals" / "scenarios.md",
        ROOT / "scenarios.md",
    ]
    for c in candidates:
        if c.exists():
            return c
    raise FileNotFoundError(
        f"Could not locate scenarios.md. Tried: {[str(c) for c in candidates]} "
        f"and --scenarios-path={explicit_path!r}."
    )


def live_router_pin(candidate_path: pathlib.Path, allow_live: bool) -> tuple:
    """Defect #4 fix: refuse to score a router that lives in the live skill tree
    unless the caller explicitly opts in.

    Returns (ok: bool, reason: str). When ok is False, the harness refuses to
    run. This prevents sub-agents from accidentally mutating the live router
    on disk during their work — they must operate on a worktree branch.

    The recommended workflow:
      1. Copy router to <bundle>/branches/exp-NN/SKILL.md (or a worktree).
      2. Pass that path as --candidate.
      3. Live router under skills/... remains untouched.
    """
    try:
        candidate_path.relative_to(LIVE_TREE_MARKER)
        in_live_tree = True
    except ValueError:
        in_live_tree = False
    if not in_live_tree:
        return True, "candidate_outside_live_skill_tree"
    if allow_live:
        return True, "live_router_override"
    return False, (
        "candidate lives under the live skill tree "
        f"({LIVE_TREE_MARKER}); refusing to run. "
        "Copy the router to a worktree-isolated path "
        "(e.g. <bundle>/branches/exp-NN/SKILL.md) and pass that as --candidate. "
        "Override with --allow-live-router if you really mean it."
    )


def structural_rules(candidate_path, candidate_text):
    """Hard structural gates. Any failure here is a blocking failure."""
    rules = {}
    text = candidate_text or ""
    if candidate_path.is_file():
        rules["candidate_is_router_md"] = (
            "name: edge-research" in text and "## Routing Decision" in text
        )
    else:
        rules["candidate_loaded"] = candidate_path.exists()
    rules["has_router"] = (SKILL_ROOT / "edge-research" / "SKILL.md").exists()
    rules["has_specialists"] = all(
        (SKILL_ROOT / f"edge-research-{s}" / "SKILL.md").exists()
        for s in ["code", "strategy", "system", "performance"]
    )
    rules["has_harvest"] = (SKILL_ROOT / "edge-research-harvest" / "SKILL.md").exists()
    # Router-text discipline gates — apply whenever the candidate path mentions
    # edge-research, regardless of leaf filename. (exp-06 fix: previously gated
    # on `candidate_path.name == "SKILL.md"`, which let bundle convention
    # `SKILL-router.md` bypass size discipline.)
    if candidate_path.is_file() and "edge-research" in str(candidate_path):
        rules["router_under_5000_chars"] = len(text) <= ROUTER_MAX_CHARS
        rules["router_under_100_lines"] = text.count("\n") <= ROUTER_MAX_LINES
        rules["router_has_decision_record"] = "Routing Decision Record" in text
        # exp-06: gate adversarial-rule presence. A future patch could silently
        # remove the inline reframe rules and the harness would not catch it
        # without this gate. The patched router must contain the inline
        # "Adversarial Sub-case Recognition" section. Match the literal H2
        # heading marker (`## `) so a router that mentions the phrase in
        # prose without an actual section doesn't satisfy the gate.
        rules["adversarial_inline"] = "## Adversarial Sub-case Recognition" in text
        # exp-06: alias for the loosened size-discipline check (was the
        # bypassed gate condition). Passes whenever router_under_5000_chars
        # passes; kept as a separate key so the rubric can score it directly.
        rules["router_size_discipline"] = rules["router_under_5000_chars"]
    return rules


# Allowed specialist values for `classified_as:` — the 5-question ladder's outputs.
ALLOWED_CLASSIFICATIONS = {
    "strategy", "code", "system", "performance", "harvest",
    # Primary specialist names (post-rebrand):
    "edge-research-strategy", "edge-research-code", "edge-research-system",
    "edge-research-performance", "edge-research-harvest",
    # Legacy aliases (pre-rebrand; tolerated for old preflights):
    "autoresearch-strategy", "autoresearch-code", "autoresearch-system",
    "autoresearch-performance", "experiment-harvest",
}


def preflight_gate(preflight_path: pathlib.Path, expected_harness_hash: str):
    """Returns (ok: bool, fields: dict, failures: list, preflight_hash: str).

    The four checks, all required:
      1. file exists
      2. has `classified_as:` with an allowed value
      3. has `specialist_loaded:` with the matching specialist
      4. has `harness_hash:` matching the live harness's scenarios.md hash
    """
    failures = []
    fields = {"classified_as": "", "specialist_loaded": "", "harness_hash": ""}
    if not preflight_path.exists():
        failures.append("preflight_missing")
        return False, fields, failures, ""
    preflight_hash = sha256_file(preflight_path)
    text = preflight_path.read_text(encoding="utf-8", errors="replace")

    # Extract the three required fields. Tolerate whitespace and `=` separators.
    def extract(field):
        # Match `field: value` (or `field = value`) on its own line.
        # Empty value returns "" so the caller treats it as missing — not
        # as capturing the next line. Implemented line-by-line to avoid
        # regex greediness eating the trailing newline.
        for raw_line in text.splitlines():
            stripped = raw_line.strip()
            m = re.match(rf"(?i)^{field}\s*[:=]\s*(.*)$", stripped)
            if m:
                value = m.group(1).strip()
                return value if value else ""
        return ""

    classified_as = extract("classified_as")
    specialist_loaded = extract("specialist_loaded")
    preflight_harness_hash = extract("harness_hash")

    fields = {
        "classified_as": classified_as,
        "specialist_loaded": specialist_loaded,
        "harness_hash": preflight_harness_hash,
    }

    if classified_as not in ALLOWED_CLASSIFICATIONS:
        failures.append(f"classified_as_invalid:{classified_as!r}")

    if not specialist_loaded:
        failures.append("specialist_loaded_missing")
    elif specialist_loaded not in {
        "edge-research-strategy", "edge-research-code", "edge-research-system",
        "edge-research-performance", "edge-research-harvest",
        # Legacy aliases:
        "autoresearch-strategy", "autoresearch-code", "autoresearch-system",
        "autoresearch-performance", "experiment-harvest",
    }:
        failures.append(f"specialist_loaded_invalid:{specialist_loaded!r}")

    # Harness hash check is short-prefix only — first 16 hex chars — so the
    # preflight doesn't have to pin the full hash, just enough to detect
    # harness drift. Live harness uses [:16] too, so this stays comparable.
    expected_short = expected_harness_hash[:16]
    if preflight_harness_hash != expected_short:
        failures.append(
            f"harness_hash_mismatch:{preflight_harness_hash!r}!={expected_short!r}"
        )

    return len(failures) == 0, fields, failures, preflight_hash


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--candidate", required=True)
    ap.add_argument("--preflight", required=True,
                    help="Path to runs/<name>/preflight.md. REQUIRED since exp-02.")
    ap.add_argument("--experiment", required=True)
    ap.add_argument("--description", required=True)
    ap.add_argument("--baseline-kind", default="current-real")
    ap.add_argument("--primary-score", type=float, default=0.0)
    ap.add_argument("--max-score", type=float, default=40.0)
    ap.add_argument("--worst-case-delta", type=float, default=0.0)
    ap.add_argument("--per-case-scores", default="")
    ap.add_argument("--status", default="discard")
    # Defect #3 fix.
    ap.add_argument("--scenarios-path", default="",
                    help="Path to scenarios.md. If empty, harness probes "
                         "ROOT/evals/scenarios.md then ROOT/scenarios.md.")
    # Defect #4 fix.
    ap.add_argument("--allow-live-router", action="store_true",
                    help="Allow scoring a router that lives under the live "
                         "skill tree (AppData/.../skills/...). Default off; "
                         "use only when you intentionally want to score the "
                         "live router.")
    args = ap.parse_args()

    started = datetime.datetime.now(datetime.UTC)
    cand = pathlib.Path(args.candidate).resolve()
    preflight_path = pathlib.Path(args.preflight).resolve()

    # Defect #4 fix — refuse to score a router under the live skill tree.
    pin_ok, pin_reason = live_router_pin(cand, args.allow_live_router)
    if not pin_ok:
        print(json.dumps({
            "crash": True,
            "reason": "live_router_pin_failed",
            "detail": pin_reason,
            "row_written": False,
        }, indent=2))
        sys.exit(2)

    candidate_text = ""
    if cand.is_file():
        try:
            candidate_text = cand.read_text(encoding="utf-8")
        except Exception:
            candidate_text = ""

    rules = structural_rules(cand, candidate_text)
    blocking_structural = [k for k, v in rules.items() if not v]

    # Defect #3 fix — configurable scenarios path.
    try:
        scenarios_p = resolve_senarios_path(args.scenarios_path)
    except FileNotFoundError as e:
        print(json.dumps({
            "crash": True,
            "reason": "scenarios_not_found",
            "detail": str(e),
            "row_written": False,
        }, indent=2))
        sys.exit(2)
    harness_hash_full = sha256_file(scenarios_p)
    harness_hash_short = harness_hash_full[:16]

    # Preflight gate — unchanged from exp-02.
    preflight_ok, preflight_fields, preflight_failures, preflight_hash = (
        preflight_gate(preflight_path, harness_hash_full)
    )

    if cand.is_dir():
        artifact_hash, _ = sha256_dir(cand)
    else:
        artifact_hash = sha256_file(cand)

    ended = datetime.datetime.now(datetime.UTC)

    # If preflight failed, crash the run — no row written.
    if not preflight_ok:
        print(json.dumps({
            "crash": True,
            "reason": "preflight_gate_failed",
            "preflight_failures": preflight_failures,
            "preflight_fields": preflight_fields,
            "blocking_structural": blocking_structural,
            "row_written": False,
        }, indent=2))
        sys.exit(2)

    blocking = blocking_structural  # preflight failures already prevented the write

    results_path = ROOT / "results.tsv"
    write_header = not results_path.exists()
    with open(results_path, "a", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=SCHEMA, delimiter="\t")
        if write_header:
            w.writeheader()
        w.writerow({
            "generation": "2",
            "experiment": args.experiment,
            "baseline_kind": args.baseline_kind,
            "harness_hash": harness_hash_short,
            "artifact_hash": artifact_hash[:16],
            "primary_score": f"{args.primary_score:.2f}",
            "max_score": f"{args.max_score:.2f}",
            "blocking_failures": ",".join(blocking) or "none",
            "worst_case_delta": f"{args.worst_case_delta:+.2f}",
            "per_case_scores": args.per_case_scores[:120],
            "status": args.status,
            "duration_s": f"{(ended-started).total_seconds():.2f}",
            "calls": "0",
            "tokens": "0",
            "cost_usd": "0.00",
            "preflight_hash": preflight_hash[:16],
            "classified_as": preflight_fields["classified_as"],
            "preflight_ok": "true",
            "description": args.description[:200],
        })

    print(json.dumps({
        "row_written": True,
        "artifact_hash": artifact_hash[:16],
        "preflight_hash": preflight_hash[:16],
        "rules": rules,
        "blocking_failures": blocking,
        "preflight_fields": preflight_fields,
        "router_chars": len(candidate_text) if candidate_text else None,
        "router_lines": candidate_text.count("\n") if candidate_text else None,
        "scenarios_path": str(scenarios_p),
        "live_router_pin": pin_reason,
    }, indent=2))


if __name__ == "__main__":
    main()