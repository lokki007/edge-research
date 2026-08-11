# Changelog

Public, audit-ready changelog. Per-experiment entries track hypothesis,
mutation, metric vector, per-case deltas, evidence tier, and
keep/discard/crash reason. See `changelog.md` in this repo for the
complete per-experiment detail (this file is a curated summary).

## [1.0.0] — 2026-08-11

Initial open-source release.

### What ships

- **Router** (`skills/edge-research/SKILL.md`) — 5-question routing
  ladder with branch #6 for parallel branches.
- **Five specialists** (`skills/edge-research-{code,strategy,system,performance,harvest}/`)
  with structural rules enforcing artifact-class-specific evidence
  gates.
- **Eight references** (`skills/edge-research/references/`) covering
  protocol, anti-gaming, parallel-lane discipline, deployment drift,
  independent-judge pattern, multi-lane recovery, and rebrand
  positioning.
- **Templates** (`skills/edge-research/templates/`) — `preflight.md`
  (10-item template), `post-run.md` (three sections), `Makefile`
  (four core targets), `harness.py` (frozen-schema row writer),
  `run.py`, `diff_rows.py`.
- **Frozen rubric** (`evals/scenarios.md`) — 5 scenarios × 8 binary
  checks.
- **Harness** (`harness.py`) — 9 structural rules: candidate identity,
  router/harvest/specialists existence, size discipline, decision
  record, adversarial-rule presence, path-content predicate, and
  live-router pin.
- **Worked example** — six experiments (exp-00 through exp-06) with
  two independent judges confirming patches closed the defects the
  running session missed. Full audit trail: `changelog.md`,
  `post-run.md`, `results.tsv`, `judge-bundle/verdict.md`.

### Provenance

EdgeResearch is a methodology port of
[karpathy/autoresearch](https://github.com/karpathy/autoresearch)
(March 2026, MIT). Karpathy's repo proved the four-step loop can run
autonomously overnight on a real artifact (single-GPU nanoGPT
training, 5-min budget, val_bpb metric) and produce measurable
improvements. EdgeResearch extends the loop to prompts, copy, code,
system architectures, and performance targets — with adversarial-sub-
case recognition, parallel-lane discipline, and a two-judge-minimum
pattern for saturated rubrics.

### Inspiration

The four-step loop is short. The hard part is what each step demands
for each artifact class. Karpathy's repo solved it for a single
artifact (Python model file); EdgeResearch is the methodology port that
makes it portable.