# exp-04 — example preflight (judge-bundle)

## Objective
Sample preflight the judge agent can copy. The harness structural_rules
require classified_as + specialist_loaded + harness_hash matching the
frozen scenarios.md. Use this as a starting point; edit the rationale
to match your scenario.

## Target
`edge-research` router (router SKILL.md) under evaluation by an
independent judge.

## Mode
edge-research-code (the router itself is a bounded executable skill that
routes to specialists; evaluating it is a code-shaped task with
deterministic structural gates).

Specialist loaded: edge-research-code.

## Frozen harness
- evals/scenarios.md (5 × 8 = 40 max) — UNCHANGED from exp-02
- harness.py SHA256 (first 16 hex chars, computed at run time)
- Schema extended with: preflight_hash, classified_as, preflight_ok

## Metric vector
Same as exp-01 / exp-02 — 5 scenarios × 8 binary checks (max 40).

classified_as: code
classification_rationale: This is an evaluation of the router skill itself, which is a code-shaped artifact with structural gates — routes to edge-research-code.
specialist_loaded: edge-research-code
harness_frozen_at: 2026-08-10T22:30:00Z
harness_hash: 0183ad6d5e76ad5e