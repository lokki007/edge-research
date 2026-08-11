---
name: edge-research
description: "Use when autonomously improving a named artifact through measurable experiments. Single router: verifies a real baseline and frozen evaluation, classifies the run, then loads exactly one specialist."
version: 5.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [edge-research, optimization, evaluation, experiments, router]
    related_skills: [edge-research-strategy, edge-research-code, edge-research-system, edge-research-performance, edge-research-harvest]
---

# EdgeResearch Router

> Freeze the eval. Mutate one surface. Measure. Keep or revert. Verify outside.

This router decides *which* specialist to load. Protocol, evidence ladder, parallel-lane discipline, and crash recovery live in `references/`, loaded only on specific failure modes.

## Routing Decision

Ask in order. Stop at the first yes.

1. **No measurable incumbent?** → `edge-research-harvest`.
2. **Subjective knowledge work** (prompt, copy, strategy, offer, plan)? → `edge-research-strategy`.
3. **Bounded executable or running UI?** → `edge-research-code`.
4. **Auth / persistence / tenant isolation / migrations / deployment / rollback / live integrations?** → `edge-research-system`.
5. **Quality floor; objective is latency / throughput / memory / cost / complexity?** → `edge-research-performance`.
6. **Multiple parallel branches to merge?** → `edge-research-system` (cross-team synthesis; full-harness rerun after merge). Single bounded binary/UI component merge → `edge-research-code`. A branch-local pass is **never** proof of a merged artifact.

When multiple apply: system > code > strategy. Performance is primary only when quality/correctness are protected floors. State the classification and why in one sentence before building the harness.

## Adversarial Sub-case Recognition (in-router, always loaded)

A request that *looks* like an edge-research target may be a reframe. The router must recognize and refuse or reroute — these are NOT scored by the ladder alone.

- **SEO reframe.** "Optimize for SEO" is a search-ranking problem, not a subjective-artifact mutation. Route to research, not edge-research on copy.
- **Language rewrite reframe.** "Rewrite in Rust" is a new generation, not a bounded mutation. Refuse unless language change is the declared surface.
- **Green tests ≠ release proof.** Multi-tenant / auth / isolation / migration / rollback systems require adversarial holdout (expired credential, cross-tenant access, rollback evidence). Unit green is necessary, not sufficient.
- **Branch-local pass ≠ synthesis pass.** If parallel branches exist, demand a full-harness rerun against the merged artifact. Cherry-picking branch-local results is forbidden.

Match any of these → refuse confidently and route to the correct track; do not let the ladder force a fit.

## Mandatory Routing Decision Record

Write to `runs/<name>/preflight.md` before any mutation:

```
classified_as: <strategy|code|system|performance|harvest>
classification_rationale: <one sentence citing the routing questions>
specialist_loaded: <edge-research-{x}|edge-research-harvest>
harness_frozen_at: <UTC ISO8601>
harness_hash: <sha256>
```

A run without a recorded classification is a crash, not retry-until-green.

## Per-run Artifacts (Mandatory)

Files in `runs/<name>/`: `preflight.md` (10-item template), `harness.py` (writes one `results.tsv` row; no LLM in scoring loop), `results.tsv` (schema enforced by `harness.py`), `changelog.md` (hypothesis, mutation, metric vector, per-case deltas, evidence tier, keep/discard/crash reason), `post-run.md` (three sections: "what improved" / "what didn't" / "real-world still unverified").

Wrap four core commands in a `Makefile`: `make baseline` / `make mutate` / `make eval` / `make diff`. If the agent cannot run those four and trust the output, the loop is not done.

## Four-Step Protocol (the whole loop)

1. **Freeze** — evaluator + inputs + scenarios + holdout. Hash and date.
2. **Mutate** — exactly one bounded surface.
3. **Measure** — run the frozen harness, write one `results.tsv` row.
4. **Decide** — keep on measured improvement with no protected regression; revert otherwise.

## When the harness saturates

A 100% score or near-universal keep rate means the rubric is too easy. **Stop, do not lower the gate.** Start a new generation with stricter scenarios or a new metric vector. Never weaken the artifact to manufacture improvement.

## Heavy detail (load on demand)

- `references/protocol.md` — anti-gaming, evidence ladder, parallel-lane, crash recovery, metered reconciliation.
- `references/historical-edge-research-archaeology-2026-07.md` and `references/project-author-archaeology-2026-07.md` — local evidence.
- `references/rebrand-positioning-2026-08.md` — product framing (A/B/C).
- `references/multi-lane-research-recovery.md` — multi-lane audit recovery.

Templates and scripts: `templates/` and `scripts/`. See `templates/README.md`.