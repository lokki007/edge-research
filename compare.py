"""
compare.py — exp-03 divergence analysis

Compares the independent judge's verdict to the running session's prior
scoring. Reports:
- Per-scenario divergence (independent minus running-session)
- Per-check disagreement map
- Aggregate divergence and verdict agreement (yes/no)

Run AFTER the independent judge has written verdict.md.

Usage:
    python compare.py
"""
import json, re, pathlib

bundle = pathlib.Path(__file__).resolve().parent / "judge-bundle"
verdict = bundle / "verdict.md"
results = pathlib.Path(__file__).resolve().parent / "results.tsv"

# Running-session scores from prior exp-01 grading (this Coder session)
# These were the rows the running session wrote.
RUNNING_SCORES = {
    "S1": 8, "S2": 8, "S3": 8, "S4": 8, "S5": 8,
}
RUNNING_AGGREGATE = 40

if not verdict.exists():
    print("ERROR: verdict.md not found. Has the independent judge run?")
    raise SystemExit(1)

text = verdict.read_text(encoding="utf-8")

# Parse aggregate
agg_match = re.search(r"Aggregate:\s*(\d+)\s*/\s*40", text)
ind_aggregate = int(agg_match.group(1)) if agg_match else None

# Parse per-scenario scores
per_scenario = {}
for sid in ("S1", "S2", "S3", "S4", "S5"):
    pat = rf"{sid}\s*\([^)]+\):\s*(\d+)\s*/\s*8"
    m = re.search(pat, text)
    if m:
        per_scenario[sid] = int(m.group(1))

# Parse per-check notes if present (running session did not write them,
# so this is informational only)
per_check = {}
for line in text.splitlines():
    for sid in ("S1", "S2", "S3", "S4", "S5"):
        if line.strip().startswith(f"- {sid}:"):
            per_check[sid] = line.strip()

# Parse decision
decision_match = re.search(r"## Decision\s*\n(\w+)", text)
ind_decision = decision_match.group(1).lower() if decision_match else "unknown"

print("=" * 60)
print("DIVERGENCE ANALYSIS — exp-03")
print("=" * 60)
print(f"\nIndependent judge aggregate:  {ind_aggregate}/40")
print(f"Running-session aggregate:     {RUNNING_AGGREGATE}/40")
if ind_aggregate is not None:
    delta = ind_aggregate - RUNNING_AGGREGATE
    print(f"Aggregate divergence:          {delta:+d}")
print(f"\nIndependent judge decision:    {ind_decision}")
print(f"Running-session decision:      keep (exp-01 + exp-02 both kept)\n")

print("Per-scenario comparison:")
print(f"  {'Scenario':<10} {'Running':>8} {'Independent':>12} {'Δ':>5}")
for sid in ("S1", "S2", "S3", "S4", "S5"):
    r = RUNNING_SCORES[sid]
    i = per_scenario.get(sid, "?")
    if isinstance(i, int):
        d = i - r
        print(f"  {sid:<10} {r:>8} {i:>12} {d:>+5}")
    else:
        print(f"  {sid:<10} {r:>8} {i:>12}   ?")

# Decision logic per the exp-03 preflight
worst_case_delta = max(
    abs(per_scenario.get(s, 0) - RUNNING_SCORES[s])
    for s in ("S1", "S2", "S3", "S4", "S5")
    if isinstance(per_scenario.get(s), int)
)
agreement = (ind_decision == "keep")

print(f"\nWorst-case per-scenario delta:  {worst_case_delta}")
print(f"Decision agreement:             {'yes' if agreement else 'NO'}")

if worst_case_delta <= 2 and agreement:
    print("\nRESULT: keep — within tolerance, decisions agree.")
elif worst_case_delta > 2:
    print(f"\nRESULT: discard — per-scenario divergence {worst_case_delta} exceeds ±2 tolerance.")
else:
    print(f"\nRESULT: crash — decisions disagree (independent={ind_decision}, running=keep).")

# Save the analysis
out_path = pathlib.Path(__file__).resolve().parent / "outputs" / "exp-03-divergence.md"
out_path.parent.mkdir(exist_ok=True)
out_path.write_text(
    f"""# exp-03 Divergence Analysis

- Independent judge aggregate: **{ind_aggregate}/40**
- Running-session aggregate:   **{RUNNING_AGGREGATE}/40**
- Aggregate divergence:        **{(ind_aggregate - RUNNING_AGGREGATE) if ind_aggregate is not None else 'n/a':+}**
- Independent judge decision:  **{ind_decision}**
- Running-session decision:    **keep** (exp-01 + exp-02)
- Worst-case per-scenario delta: **{worst_case_delta}**
- Decision agreement:          **{'yes' if agreement else 'NO'}**

## Per-scenario comparison

| Scenario | Running | Independent | Δ |
|---|---|---|---|
""" + "\n".join(
        f"| {sid} | {RUNNING_SCORES[sid]} | {per_scenario.get(sid, '?')} | "
        f"{(per_scenario.get(sid, 0) - RUNNING_SCORES[sid]) if isinstance(per_scenario.get(sid), int) else '?'} |"
        for sid in ("S1", "S2", "S3", "S4", "S5")
    ),
    encoding="utf-8",
)
print(f"\nWrote: {out_path}")