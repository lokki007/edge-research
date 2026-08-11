# exp-03 — preflight (independent judge re-score)

## Objective
Validate or falsify the saturated-rubric hypothesis from exp-02 by having
an independent judge re-score the same 5 scenarios against the same
artifacts without prior context.

## Target
No file mutation. This is a measurement experiment only.

## Mode
autoresearch-system (cross-agent verification with E2E behavior proof).
Specialist loaded: autoresearch-system.

## Frozen harness
- evals/scenarios.md (5 × 8 = 40 max)
- judge-bundle/ contains only the artifacts to be scored; no prior scores
- The independent judge is a fresh sub-agent, separate context, separate model route

## Metric vector
- Primary: aggregate rubric score from independent judge
- Secondary: per-scenario divergence from running-session scores
- Worst-case: any scenario where independent judge scores 0 while running
  session scored 8 (or vice versa) — that's a real disagreement
- Decision rubric: keep if aggregate within ±2 of running session; discard
  if divergence exceeds ±2 on any scenario; crash if judge cannot complete

## Development cases
1. Independent judge scores all 5 scenarios → verdict.md exists
2. Compare per-check results to running-session scoring
3. Compute divergence metric

## Holdout
A future generation can add a second independent judge for inter-rater
reliability; not in scope for exp-03.

## Budget
- 1 sub-agent dispatch
- 1 verdict.md
- ≤1 row in results.tsv

## Baseline provenance
current-real (artifacts as of exp-02 keep).

## Evidence plan
- Static: verdict.md exists with the required shape
- Deterministic: divergence metric computed from per-check comparison
- Runtime: sub-agent successfully scored 5 scenarios

classified_as: system
classification_rationale: Independent judge verification across sub-agent boundary; routes to autoresearch-system for cross-agent verification.
specialist_loaded: autoresearch-system
harness_hash: 0183ad6d5e76ad5e
