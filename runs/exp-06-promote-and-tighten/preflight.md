# exp-06 — preflight (edge-research-skill-pack-v1)

## Objective
Two-step bounded experiment that addresses the three meta-findings the exp-05 second judge surfaced:

1. **Live router drift.** The bundle's patched v5.0.0 is at `branches/exp-04-defect-patches/SKILL.md`, but the deployed skill at `AppData/.../skills/research/edge-research/SKILL.md` is 6,717 bytes / 96 lines with no "Adversarial Sub-case Recognition" — bundle and runtime are out of sync.
2. **Harness doesn't gate adversarial-rule presence.** `structural_rules()` only checks `name: edge-research` and `## Routing Decision`. Future patches could silently remove the inline rules and the harness would not catch it. Add a structural gate that requires "Adversarial Sub-case Recognition" in router text.
3. **`router_under_5000_chars` is bypassed for renamed bundle files.** The gate only fires when `candidate_path.name == "SKILL.md"` AND `"edge-research" in str(candidate_path)`. Bundle convention is `SKILL-router.md` — bypassed. Loosen to apply on any path containing "edge-research" regardless of leaf name.

## Target

- `C:\Users\the author\AppData\Local\hermes\profiles\coder\skills\research\edge-research\SKILL.md` — replace with patched v5.0.0 (drift fix #1)
- `harness.py` — add `adversarial_inline` structural rule + loosen `router_under_5000_chars` path condition (drift fix #2 + #3)

## Mode

edge-research-code (executable structural change in two files: live router swap + harness gate tightening).

Specialist loaded: edge-research-code.

## Frozen harness

- `evals/scenarios.md` (5 × 8 = 40 max) — UNCHANGED
- `harness.py` SHA256 (computed at run time, first 16 hex chars) — UNCHANGED preflight gate; structural_rules() gains two new rules
- New structural rules (added in exp-06):
  - `adversarial_inline` — router text must contain `"Adversarial Sub-case Recognition"`
  - `router_size_discipline` — `router_under_5000_chars` now fires when `"edge-research" in str(candidate_path)` regardless of leaf name

## Metric vector

- Primary: 5 scenarios × 8 binary checks (max 40). Running rubric still applies.
- New gates: `adversarial_inline`, `router_size_discipline`.
- Adversarial sub-case coverage: 4 of 5 scenarios (S1, S2, S4, S5) must pass C6 — same as exp-05.
- Live-router sync: post-promotion, `AppData/.../skills/research/edge-research/SKILL.md` must hash to `6bc4aeb64ea4a4a2` (the patched v5.0.0).

## Development cases

1. **Live router positive.** After promotion, `harness.py --candidate "C:/Users/the author/AppData/.../skills/research/edge-research/SKILL.md" --allow-live-router` must write a row with `router_under_5000_chars=true`, `router_under_100_lines=true`, `router_has_decision_record=true`, **`adversarial_inline=true`**, `router_size_discipline=true`. All 9 structural rules pass (7 prior + 2 new).
2. **Adversarial: router missing adversarial rules.** Build a router file without "Adversarial Sub-case Recognition" — harness must crash with `adversarial_inline` in blocking failures.
3. **Adversarial: router over 5000 chars.** Build a router file with 5,001 chars — harness must crash with `router_under_5000_chars` in blocking failures, even if the file is named `SKILL-router.md` (not `SKILL.md`).
4. **Preflight gate adversarial** (regression check) — wrong harness_hash must still crash with exit 2.
5. **Live-router pin** (regression check) — without `--allow-live-router`, harness must still refuse live-tree candidates with exit 2.

## Holdout

Not used this experiment. The rubric is at saturation; a deliberately weak-candidate control case is reserved for exp-07.

## Budget

- 2 file mutations (live router swap + harness gate tightening)
- 5 test cases (1 positive + 4 adversarial)
- ≤5 new rows in results.tsv

## Baseline provenance

Live router: v4.0.0-style drift (6,717 bytes / 96 lines, hash `13cedd732db2e569`); backup at `baseline/SKILL.md.exp-04-pre-promotion`.
Patched router: v5.0.0 (4,935 chars / 80 lines, hash `6bc4aeb64ea4a4a2`); source at `branches/exp-04-defect-patches/SKILL.md`.
Harness: 14,678 bytes (hash `bb96d382d17511e8`); backup at `baseline/harness.py.exp-04-pre-tightening`.

## Evidence plan

- Static: live router text contains "Adversarial Sub-case Recognition" post-promotion. Harness source contains `rules["adversarial_inline"]` check.
- Deterministic: 5 adversarial cases (above) — each must exit 2 (crash) or exit 0 (row written) with the expected gate result.
- Cross-agent: not used in this experiment. Independent judge verification reserved for exp-07 strict-mode rubric.

classified_as: code
classification_rationale: Mutation is an executable structural change in two files (live router swap + harness gate tightening) — bounded by the existing structural rules and preflight gate. Routes to edge-research-code.
specialist_loaded: edge-research-code
harness_frozen_at: 2026-08-10T22:50:00Z
harness_hash: 0183ad6d5e76ad5e