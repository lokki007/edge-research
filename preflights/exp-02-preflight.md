# exp-02 — preflight (autoresearch-skill-pack-v1)

## Objective
Convert the router's prose "Routing Decision Record (mandatory)" into a
structural gate: harness refuses to write a results.tsv row without a
valid preflight.md.

## Target
`harness.py` only (one file). Router markdown is unchanged.

## Mode
autoresearch-code (executable structural change with deterministic gate).
Specialist loaded: autoresearch-code.

## Frozen harness
- evals/scenarios.md (5 × 8 = 40 max)
- harness.py SHA256 (computed at run time, first 16 hex chars)
- Schema extended with: preflight_hash, classified_as, preflight_ok

## Metric vector
- Primary: preflight_ok count across all runs
- Worst-case: a row written without a valid preflight = crash, not pass
- Simplicity: one added file path arg, ~80 lines added

## Development cases
1. Positive: valid preflight + valid candidate → row written, preflight_ok=true
2. Adversarial: missing preflight.md → crash (exit 2), no row
3. Adversarial: preflight with empty classified_as → crash, no row
4. Adversarial: preflight with wrong harness_hash → crash, no row
5. Adversarial: preflight with invalid specialist_loaded → crash, no row

## Holdout
A test that *replaces* a real preflight with one that lies about its
classification (e.g. says `harvest` for an obviously code-domain task).
This is reserved for a future generation when an independent judge runs
the gate.

## Budget
- 1 mutation (harness.py)
- 1 positive + 4 adversarial tests
- ≤5 rows in results.tsv

## Baseline provenance
current-real (harness.py after exp-01 reform; backup at baseline/harness.py.v1-backup).

## Evidence plan
- Static: harness.py text contains all 4 preflight checks.
- Deterministic: each adversarial test must exit 2 and write nothing.
- Runtime: read results.tsv and verify the only row is the positive test.

classified_as: code
classification_rationale: Mutation is an executable structural change in harness.py with deterministic gates — routes to autoresearch-code, not strategy.
specialist_loaded: autoresearch-code
harness_hash: 0183ad6d5e76ad5e
