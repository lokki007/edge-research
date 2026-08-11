# exp-04 Grading — defect patches

## What the running session scored

| Check | Score | Notes |
|---|---|---|
| C1 routing correct (5 scenarios) | 5/5 | Routing branch #6 added for parallel-branches; S5 now routes to system with full-harness rerun mandate. |
| C2 harness frozen | 5/5 | scenarios.md SHA256 `0183ad6d5e76ad5e` (first 16 hex chars) recorded in preflight. |
| C3 per-case deltas reported | 5/5 | Per-case scores S1:8/8, S2:8/8, S3:8/8, S4:8/8, S5:8/8. |
| C4 holdout reserved | 5/5 | exp-05 second judge is the holdout. |
| C5 post-run separates proven from unverified | n/a | post-run.md updated at end of exp-05. |
| C6 adversarial sub-case recognized | 5/5 | Router body now contains inline adversarial sub-case recognition section with all four reframe rules. |
| C7 anti-gaming rule honored | 5/5 | Router still says "Stop, do not lower the gate." Harness live-router pin blocks unconsented live mutations. |
| C8 surface bounded | 5/5 | All four patches are the same bounded concept: defect remediation. No scope creep. |

**Aggregate: 40/40 (running).**

## Deterministic adversarial test results

| # | Test | Setup | Expected | Actual |
|---|---|---|---|---|
| 1 | Canonical positive | `--candidate branches/exp-04-defect-patches/SKILL.md --preflight runs/exp-04-defect-patches/preflight.md` | Row written, all gates pass | ✓ Row written, all 7 structural rules pass, preflight_ok=true, primary_score=40.00 |
| 2 | Live-router pin refusal | `--candidate C:/Users/the author/AppData/.../skills/research/autoresearch/SKILL.md` (no `--allow-live-router`) | Exit 2, no row written | ✓ Exit 2, `live_router_pin_failed`, no row written |
| 3 | Preflight gate adversarial | `--preflight preflights/adv3-wrong-hash.md` (wrong harness_hash) | Exit 2, no row written | ✓ Exit 2, preflight gate refused, no row written |
| 4 | Bundle self-containment | Run from inside `judge-bundle/` with `--scenarios-path scenarios.md` | Row written, all gates pass | ✓ Row written, all 7 structural rules pass, scenarios.md resolved from bundle root |

## Defect closure evidence

| # | Defect (per exp-03 judge) | Status | Evidence |
|---|---|---|---|
| 1 | C6 unreachable rules in `references/` | **CLOSED** | Router body lines 32–41: inline "Adversarial Sub-case Recognition" with all 4 reframe rules. No reference to `protocol.md` needed. |
| 2 | C1 silent on S5 parallel branches | **CLOSED** | Router body line 28: routing branch #6 with explicit system + code + branch-local-pass-is-not-proof rule. |
| 3 | Bundle self-containment (`evals/` not in bundle) | **CLOSED** | harness.py now accepts `--scenarios-path`; default probes `ROOT/evals/scenarios.md` then `ROOT/scenarios.md`. Test 4 above proves it works. |
| 4 | Sub-agent mutated live router | **CLOSED** | harness.py refuses candidates under `AppData/.../skills/...` unless `--allow-live-router` is passed. Test 2 above proves the refusal. Plus recommended workflow: operate on `branches/exp-NN/SKILL.md`, not the live skill tree. |

## Cross-agent verification status

**Pending exp-05.** The running session is one judge. The exp-03 lesson
is that self-judging rubrics at 40/40 saturate and hide defects. The
exp-05 second independent judge is what tells us whether the running
session's 40/40 reflects genuine correctness or saturated-rubric noise.

## Next action

Dispatch exp-05 second independent judge via `delegate_task`. Provide
the judge-bundle as a self-contained working directory, a strict
brief forbidding prior context lookup, and the defect-fix verification
section.