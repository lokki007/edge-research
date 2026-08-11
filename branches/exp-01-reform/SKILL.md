---
name: autoresearch
description: "Use when autonomously improving a named artifact through measurable experiments. Single router: verifies a real baseline and frozen evaluation, classifies the run, then loads exactly one specialist. See references/protocol.md for full anti-gaming, evidence, and parallel-lane rules; load only on demand."
version: 4.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [autoresearch, optimization, evaluation, experiments, router]
    related_skills: [autoresearch-strategy, autoresearch-code, autoresearch-system, autoresearch-performance, experiment-harvest]
---

# Autoresearch Router

> Freeze the eval. Mutate one surface. Measure. Keep or revert. Verify outside the harness.

This router decides *which* specialist to load. Everything else (anti-gaming rules, evidence ladder, parallel-lane discipline, crash recovery, rebrand notes) lives in `references/` and is loaded only when a specific failure mode is hit.

## Routing Decision

Ask these in order. Stop at the first yes.

1. **No measurable incumbent artifact?** → `experiment-harvest`.
2. **Subjective knowledge work** (prompt, copy, strategy, offer, plan)? → `autoresearch-strategy`.
3. **Bounded executable component or running UI?** → `autoresearch-code`.
4. **Auth, persistence, tenant isolation, migrations, deployment, rollback, live integrations?** → `autoresearch-system`.
5. **Quality/correctness is a hard floor and objective is latency, throughput, memory, cost, complexity?** → `autoresearch-performance`.

When multiple modes apply: system > code > strategy. Performance is primary only when quality/correctness are protected floors.

State the classification and why in one sentence before building the harness.

## Mandatory Routing Decision Record

Write to `runs/<name>/preflight.md` before any mutation:

```
classified_as: <strategy|code|system|performance|harvest>
classification_rationale: <one sentence citing the routing questions>
specialist_loaded: <autoresearch-{x}|experiment-harvest>
harness_frozen_at: <UTC ISO8601>
harness_hash: <sha256>
```

A run without a recorded classification is a crash, not a retry-until-green pass.

## Per-run Artifacts (Mandatory)

Every run produces these concrete files in `runs/<name>/`:

- `preflight.md` — 10-item template filled in.
- `harness.py` — one script that takes an artifact path and writes a frozen `results.tsv` row. No LLM in the scoring loop.
- `results.tsv` — schema enforced by `harness.py`.
- `changelog.md` — hypothesis, mutation, metric vector, per-case deltas, evidence tier, keep/discard/crash reason.
- `post-run.md` — three sections only: "what improved" / "what didn't" / "real-world still unverified".

Wrap the four core commands in a `Makefile`:

```
make baseline    # measure incumbent, write row 0
make mutate      # apply candidate change
make eval        # measure candidate, write row N
make diff        # show keep/revert decision
```

If the agent cannot run those four commands and trust the output, the loop is not done.

## Four-Step Protocol (the whole loop)

1. **Freeze** — evaluator + inputs + scenarios + holdout. Hash and date.
2. **Mutate** — exactly one bounded surface.
3. **Measure** — run the frozen harness, write one `results.tsv` row.
4. **Decide** — keep on measured improvement with no protected regression; revert otherwise.

## When the harness saturates

A 100% score, near-universal keep rate, or monotonic checklist completion means the rubric is too easy. **Stop, do not lower the gate.** Start a new generation with stricter scenarios or a new metric vector. Never weaken the artifact to manufacture improvement.

## Heavy detail (load on demand, not every run)

- `references/protocol.md` — anti-gaming rules, evidence ladder, parallel-lane rules, crash recovery, metered-run reconciliation.
- `references/historical-edge-research-archaeology-2026-07.md` and `references/project-author-archaeology-2026-07.md` — local evidence behind the protocol.
- `references/rebrand-positioning-2026-08.md` — product-framing analysis (Option A/B/C) captured during v0 review.
- `references/multi-lane-research-recovery.md` — multi-lane research audit recovery.

Templates and scripts live in `templates/` and `scripts/`. See `templates/README.md`.
