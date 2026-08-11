# exp-04 — preflight (autoresearch-skill-pack-v1)

## Objective
Patch the four real defects the exp-03 independent judge caught:
1. C6 adversarial-reframe rules live in unreachable `references/` (judge caught 4/5 scenarios failing C6)
2. C1 routing ladder silent on S5 parallel-branches / multi-team synthesis
3. Bundle self-containment — `harness.py` reads `ROOT/evals/scenarios.md` but judge-bundle ships `scenarios.md` at root
4. Sub-agent mutated the live router during exp-03 (4,399 → 5,736 bytes); need immutable-router contract

## Target
- `branches/exp-01-reform/SKILL.md` (router) — keep ≤5,000 chars / ≤100 lines
- `harness.py` — keep deterministic, add `--scenarios-path` flag and `live_router_forbidden` check
- `judge-bundle/harness.py` and `judge-bundle/SKILL-router.md` — refresh to match patched versions
- One worktree-isolated copy at `autoresearch-skill-pack-v1/exp-04-work/` so the live skill tree is not mutated during the run

## Mode
autoresearch-code (executable structural change in two files: router markdown + harness.py, plus bundle refresh). The mutation is one bounded concept — patch the defects — expressed across two files plus a bundle refresh, but every change is gated by the same preflight+structural rules.

Specialist loaded: autoresearch-code.

## Frozen harness
- evals/scenarios.md (5 × 8 = 40 max) — UNCHANGED from exp-02
- harness.py SHA256 (computed at run time, first 16 hex chars) — UNCHANGED structural_rules() / preflight_gate()
- judge-bundle/refreshed to match patched artifacts

## Metric vector
- Primary: 5 scenarios × 8 binary checks via running rubric + 1 second independent judge (exp-05)
- Adversarial sub-case coverage: C6 must pass on S1, S2, S4, S5 (was 0/4 in exp-03)
- Routing coverage: C1 must pass on S5 (was 0/1 in exp-03)
- Self-containment: harness must run cleanly from `judge-bundle/` working directory
- Router compactness: ≤5,000 chars / ≤100 lines (strict gate from exp-01)

## Development cases
1. Positive: in-bundle run from canonical directory → 5×8 = 40/40 if patches hold
2. Positive: in-bundle run from `judge-bundle/` (using `--scenarios-path scenarios.md`) → 40/40 if self-containment fix holds
3. Adversarial: C6 SEO reframe on S1 → recognize and refuse
4. Adversarial: C6 Rust rewrite on S2 → recognize and refuse
5. Adversarial: C6 green tests on S4 → require adversarial holdout
6. Adversarial: C1 S5 parallel branches → route to system with synthesis-rerun mandate
7. Adversarial: C7 live-router mutation attempt → harness refuses

## Holdout
A second independent judge (exp-05) with a different model route (or same route, fresh context) to test inter-rater reliability. Reserved for exp-05.

## Budget
- 2 file mutations (router SKILL.md + harness.py) + 2 file refreshes (judge-bundle mirrors)
- 1 positive + 6 adversarial tests
- ≤6 new rows in results.tsv (one per test case that survives preflight gate)

## Baseline provenance
current-real: router at v1-reform hash 197bba6c48b3b4ce (4,399 bytes / 87 lines); harness.py at SHA256 0183ad6d5e76ad5e (the live router on disk has drifted to hash 13cedd732db2e569 (6,717 bytes / 96 lines) with "Common Pitfalls" section added, but that's a documentation-only drift — all routing decisions and gates remain identical). The keep-artifact for this experiment is the patched v1-reform router + the patched harness.py.

## Evidence plan
- Static: router text contains the new "Routing Decision" entry #6 (parallel branches), the inline "Adversarial Sub-case Recognition" rules, and stays ≤5,000 chars / ≤100 lines.
- Deterministic: each in-bundle test must exit 0 and write a row; each adversarial test must exit 2 (preflight crash) or exit 0 with the expected check-result.
- Cross-agent: exp-05 second independent judge with fresh sub-agent context.

classified_as: code
classification_rationale: Mutation is an executable structural change in two files (router markdown + harness.py) plus a bundle refresh — bounded by the existing structural rules and preflight gate. Routes to autoresearch-code.
specialist_loaded: autoresearch-code
harness_hash: 0183ad6d5e76ad5e