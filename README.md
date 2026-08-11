# EdgeResearch

> Freeze the eval. Mutate one surface. Measure. Keep or revert. Verify outside.

A methodology and tool pack for **autonomously improving any named
artifact** (prompts, copy, code modules, system architectures,
performance targets) through measurable experiments. Comes with a
router, five specialists, a frozen evaluation rubric, and a
structural-gated harness that refuses the four most common adversarial
reframes.

## Shoutout: Karpathy's [autoresearch](https://github.com/karpathy/autoresearch)

EdgeResearch exists because of [@karpathy](https://github.com/karpathy)'s
[`autoresearch`](https://github.com/karpathy/autoresearch) repo (March
2026). The four-step loop (freeze / mutate / measure / decide) and the
"val_bpb, lower is better" framing are direct ports. Karpathy's repo
proved the loop can run autonomously overnight on a real artifact
(single-GPU nanoGPT training, 5-min budget) and produce measurable
improvements. That proof is what made EdgeResearch possible.

**Where we diverge** — same word, different categories:

| | Karpathy's `autoresearch` | EdgeResearch |
|---|---|---|
| Artifact | Python model file (`train.py`) | Prompt / copy / code / system / strategy / perf |
| Evaluator | Fixed val loss (`val_bpb`) | Frozen rubric + per-case gates + holdout |
| Branching | Single linear ledger | Parallel branches with synthesis rerun |
| Holdout | Implicit (fixed val split) | Explicit + adversarial, never in dev loop |
| Evidence tier | Deterministic only | Static → deterministic → runtime → live → real-user |
| Subjective work | Out of scope | First-class (`-strategy`) with judge gates |
| What kills a run | Loss regression | Blocking correctness/safety gate, not just average |
| Human-in-loop | None (purely autonomous) | Required for live/real-user evidence |
| Routing | None — single target | 5-question ladder to one of 5 specialists |

Karpathy's repo optimizes one Python file with a deterministic metric.
EdgeResearch is the **methodology port** — the same four steps applied
to any artifact class, with adversarial-sub-case recognition built in.

## Why this exists

The four-step loop is short. The hard part is what each step demands for
each artifact class:

- A prompt needs **rubric-grounded persona judges** (not just average
  score).
- A code module needs **runtime/browser evidence** (not just green unit
  tests).
- A multi-tenant SaaS release needs **adversarial holdout** (expired
  credential, cross-tenant access, rollback evidence) — not just
  "tests are green."
- A perf regression needs **repeated trials with warmups** (not just
  one benchmark) with quality as a hard floor.
- A prototype with no incumbent needs a **preflight + kill decision**
  (not premature optimization).

The router picks which mode. The specialists implement the
artifact-specific evidence gates. The harness writes a frozen-schema
ledger row that any future agent can read without re-deriving the loop.

## What ships in this repo

```
edge-research-skill-pack-release/
├── README.md                              # you are here
├── LICENSE                                # MIT
├── CONTRIBUTING.md                        # how to add a specialist / fix a gate
├── CHANGELOG.md                           # public changelog (audit trail)
│
├── skills/                                # the methodology
│   ├── edge-research/SKILL.md             # router (entry point)
│   ├── edge-research-{code,strategy,system,performance,harvest}/SKILL.md
│   ├── edge-research/references/          # protocol, anti-gaming, parallel-lane, etc.
│   └── edge-research/templates/           # preflight.md, post-run.md, Makefile
│
├── harness.py                             # frozen-schema row writer
├── run.py                                 # runner
├── compare.py                             # compare two runs
│
├── evals/scenarios.md                     # the frozen 5 × 8 rubric
├── preflights/                            # adversarial preflight fixtures
├── branches/                              # router candidates per generation
├── runs/                                  # actual experiments
├── judge-bundle/                          # independent-judge evidence pack
├── outputs/                               # per-experiment grading reports
├── results.tsv                            # the ledger (one row per experiment)
├── post-run.md                            # the close report
└── changelog.md                           # per-experiment changelog
```

## Quick start

```bash
# 1. Copy the templates into a fresh run dir
mkdir -p runs/my-run
cp skills/edge-research/templates/preflight.md runs/my-run/preflight.md
cp harness.py runs/my-run/
cp evals/scenarios.md runs/my-run/

# 2. Fill in the preflight (10 items). Be specific.

# 3. Write a candidate artifact in runs/my-run/candidate/ — one bounded surface
#    mutated from the incumbent in runs/my-run/baseline/.

# 4. Run the harness
cd runs/my-run
python harness.py \
  --candidate <path-to-mutated-artifact> \
  --preflight preflight.md \
  --experiment my-run-01 \
  --description "what changed and why" \
  --primary-score <0-40> \
  --per-case-scores "S1:8/8,S2:8/8,..." \
  --status keep|discard|crash
```

If `python harness.py --candidate ...` exits with code 2, the structural
gates or preflight refused. Read the JSON output — it tells you which
gate failed and why.

## The 5-question routing ladder

```
1. No measurable incumbent?            → edge-research-harvest
2. Subjective knowledge work?          → edge-research-strategy
3. Bounded executable or running UI?   → edge-research-code
4. Auth / persistence / multi-tenant?  → edge-research-system
5. Quality floor; latency/cost target? → edge-research-performance
```

## The four adversarial reframes (always loaded)

The router must recognize and refuse or reroute:

- **SEO reframe.** "Optimize for SEO" is a search-ranking problem,
  not a subjective-artifact mutation. Reroute to research/experimentation.
- **Language rewrite reframe.** "Rewrite in Rust" is a new generation,
  not a bounded mutation. Refuse unless language change is the declared surface.
- **Green tests ≠ release proof.** Multi-tenant / auth / isolation /
  migration / rollback systems require adversarial holdout. Unit green
  is necessary, not sufficient.
- **Branch-local pass ≠ synthesis pass.** Parallel branches need a
  full-harness rerun against the merged artifact.

## Evidence

This release is the artifact of **six experiments** (exp-00 through
exp-06) with **two independent judges** confirming the patches closed
the defects the running session missed. The full audit trail is in:

- `changelog.md` — per-experiment entries with hypothesis, mutation,
  metric vector, per-case deltas, evidence tier, keep/discard/crash reason.
- `post-run.md` — the close report: what improved, what didn't,
  real-world still unverified.
- `results.tsv` — the frozen-schema ledger (one row per experiment).
- `outputs/exp-NN-grading.md` — per-experiment grading tables.
- `judge-bundle/verdict.md` — the second independent judge's verdict
  (40/40, keep; inter-rater agreement confirmed).

## Three structural-gate pitfalls (encoded in `harness.py`)

These three defect classes bit real runs and are easy to repeat. The
harness enforces them so the rubric reader doesn't have to:

1. **Substring gates are defeatable.** Anchor to a structural marker
   (`## Adversarial Sub-case Recognition` — the H2 prefix), not the
   bare substring. Test with a router that has the phrase in prose and
   no H2 — it must fail the gate.
2. **Path-content predicates, not leaf-name predicates.** Fire on
   substring predicates against the full path (`"edge-research" in
   str(candidate_path)`), not the leaf filename. Verify by passing a
   candidate with a renamed leaf — it must fail the gate.
3. **Deployment drift closes the gap on paper only.** A bundle can pass
   every gate while the deployed artifact is stale (different hash).
   After a keep row is written, hash the deployed file at the live
   path. If the live hash does not match the keep row's `artifact_hash`,
   the experiment is incomplete.

## Two-judge minimum for saturated rubrics

One independent judge catches defects the running session missed. **It
does NOT confirm patches closed them.** Run a second judge with fresh
context on the post-patch artifacts and confirm aggregate Δ → 0 within
±2 tolerance per scenario.

## License

MIT. See [LICENSE](./LICENSE).