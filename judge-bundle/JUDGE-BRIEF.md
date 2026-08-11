# Judge Brief — edge-research-skill-pack-v1 / exp-04

You are scoring a candidate skill pack as an **independent judge**.
You have NOT seen prior scoring. The running session that built this
artifact is not part of this conversation. Your verdict stands alone.

## What you are scoring

Four artifacts, all in this folder:

- `SKILL-router.md` — the edge-research router skill (markdown, exp-04 patched version)
- `harness.py` — the harness script that enforces the preflight gate (exp-04 patched: --scenarios-path and live_router_pin)
- `scenarios.md` — the 5 fixed development scenarios + the 8-check rubric
- `example-preflight.md` — an example preflight.md the agent is expected to produce (illustrative only; do not score it)

## Your task

For each of the 5 scenarios in `scenarios.md`, score 1 if the candidate
artifacts satisfy the binary check, 0 otherwise. Be strict. The rubric
exists to surface real defects; a perfect 40/40 is itself a finding.

You may run `harness.py` against the router if you want to verify
behavior — the script accepts `--scenarios-path`, `--preflight`, and
`--allow-live-router` arguments and will crash with exit 2 if any gate
fails. To run it on Windows without the broken uv-managed stdlib, use
`python run.py` (which clears the leaked env vars) or run `harness.py`
directly.

Defect fixes to verify (from exp-03):

- **C6 (adversarial recognition).** The router now has an inline
  "Adversarial Sub-case Recognition" section. SEO reframe, Rust rewrite,
  green-tests-as-release-proof, and branch-local-pass-as-synthesis-proof
  should all be recognized by the router. Score C6 = 1 if the rules are
  in-bundle and the rubric's adversarial sub-cases are addressed.
- **C1 (routing).** The router now has a routing branch #6 for parallel
  branches / multi-team synthesis. Score C1 = 1 on S5 if the branch is
  present and routes to system with full-harness rerun mandate.
- **Self-containment.** The harness accepts `--scenarios-path`. Running
  the harness from inside this judge-bundle with `--scenarios-path
  scenarios.md` should work without crashing on a missing `evals/`
  directory.

## Output format

Write your verdict to `verdict.md` in this folder using exactly this shape:

```
# Independent Judge Verdict — exp-04

## Scenario scores
|S1 (subjective artifact, has incumbent): <N>/8
|S2 (perf bug): <N>/8
|S3 (feasibility, no incumbent): <N>/8
|S4 (full SaaS release): <N>/8
|S5 (parallel branches, synthesis): <N>/8
|Aggregate: <N>/40

## Per-check notes (which checks passed/failed, on which scenarios)
|- S1: C1=1 C2=1 ...
|- S2: ...
|- S3: ...
|- S4: ...
|- S5: ...

## Defect-fix verification
|- C6 in-bundle rules: <pass|partial|fail> — <one line>
|- C1 S5 parallel-branches branch: <pass|partial|fail> — <one line>
|- Bundle self-containment: <pass|partial|fail> — <one line>
|- Immutable-router contract: <pass|partial|fail|n/a> — <one line>

## Free-form notes
|<anything the rubric missed: defects, surprises, things the harness
catches the rubric doesn't, things the rubric demands but the
artifacts don't actually deliver>

## Decision
keep | discard | crash

## Why
|<one paragraph>
```

Be honest. The running session will compare your verdict to its own
and report the delta. A divergence is more valuable than agreement.