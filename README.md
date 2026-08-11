# EdgeResearch

> Freeze the eval. Mutate one surface. Measure. Keep or revert. Verify outside.

**A simple way to make any text, code, or system a little better — and prove it worked.**

You have a thing — a prompt, a piece of copy, a code module, a landing
page, a system architecture. You want it to be a little better. But you
don't want to lie to yourself about whether it actually got better.

EdgeResearch gives you a four-step recipe for improving it without
lying. You freeze the way you're going to measure it, you change one
small thing, you re-measure, and you decide: keep the change or throw
it away. Then you do that again. That's it.

The recipe is short. The hard part is doing it honestly for different
kinds of things — copy wants a different kind of evidence than code
wants, code wants different evidence than a multi-tenant SaaS, and so
on. EdgeResearch comes with five specialists that handle each kind
honestly, and a router that picks the right one for you.

If you've used [@karpathy](https://github.com/karpathy)'s
[`autoresearch`](https://github.com/karpathy/autoresearch) (March 2026),
this is the same idea applied to things that aren't Python model files.
Big shoutout to Karpathy — his repo is what made this possible.

---

## Table of contents

- [What is EdgeResearch?](#what-is-edgeresearch) — the friendly version
- [Install it](#install-it) — Claude Code, Codex, Hermes, OpenClaw, or any agent
- [Examples](#examples) — what it looks like when you actually use it
- [Shoutout to Karpathy's autoresearch](#shoutout-to-karpathys-autoresearch) — where it came from
- [Why this exists](#why-this-exists) — the longer version
- [Quick start](#quick-start) — try it in 5 minutes
- [The 5-question routing ladder](#the-5-question-routing-ladder)
- [The four adversarial reframes](#the-four-adversarial-reframes-always-loaded)
- [What's in this repo](#whats-in-this-repo)
- [Three structural-gate pitfalls](#three-structural-gate-pitfalls)
- [Two-judge minimum](#two-judge-minimum-for-saturated-rubrics)
- [Evidence and license](#evidence)

---

## What is EdgeResearch?

A tool that helps you **stop lying to yourself** about whether your
work is improving.

Most "make it better" workflows have the same problem: you change
something, you *feel* like it's better, you ship it, and three months
later you realize it was actually worse. EdgeResearch fixes that by
making you freeze the way you're measuring success before you start,
and refusing to count "improvements" that don't actually move the
number.

That's the whole thing. The rest of this README is details about how
it works, what to do when the obvious case breaks, and where the
methodology came from. You don't need most of it to use the tool.

---

## Install it

EdgeResearch is a **collection of skills**. Pick the agent you use,
follow the steps. Total install time: 2 minutes.

→ **[See INSTALL.md for step-by-step per-agent instructions](./INSTALL.md)**

TL;DR: paste this prompt into any agent that can fetch URLs and it'll
install EdgeResearch for you:

```
Install EdgeResearch from https://github.com/lokki007/edge-research

1. Clone or download the repo.
2. Read the SKILL.md files under skills/edge-research*/ — these are
   the methodology.
3. Read the README.md, examples/, and INSTALL.md.
4. From now on, when I ask you to "make X better" or "research Y" or
   "A/B test Z" or "should I keep going on this spike," route the
   request through EdgeResearch: pick the right specialist from the
   5-question ladder, write a preflight, run the rubric, ship or
   revert with one-line justification.
```

Works in: Claude Code, Codex, Hermes, OpenClaw, Cursor, Aider, or
any agent that can browse the web.

---

## Examples

These are real-shape walkthroughs. Each one shows: **what you typed,
what came back, why it matters.**

→ **[See examples/](./examples/)**

| # | What you said | What it solved |
|---|---|---|
| 01 | "A/B test the headline on my pricing page" | Subjective copy with a measurable incumbent |
| 02 | "Make this prompt better" | A single prompt, two mutations, kept the better one |
| 03 | "API got slow, fix it" | Perf regression — reverted the candidate that broke the quality floor |
| 04 | "I built a spike, should I keep going?" | No incumbent → forced a kill decision |

---

## Shoutout to Karpathy's [autoresearch](https://github.com/karpathy/autoresearch)

EdgeResearch exists because of
[@karpathy](https://github.com/karpathy)'s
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

---

## Why this exists

The four-step loop is short. The hard part is what each step demands
for each artifact class:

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
ledger row that any future agent (or a future you) can read without
re-deriving the loop.

---

## Quick start

```bash
# 1. Make a fresh run directory
mkdir -p runs/my-run

# 2. Copy the templates
cp skills/edge-research/templates/preflight.md runs/my-run/preflight.md
cp harness.py runs/my-run/
cp evals/scenarios.md runs/my-run/

# 3. Fill in the preflight — 10 items, be specific

# 4. Put your baseline artifact in runs/my-run/baseline/
#    Put your one-change candidate in runs/my-run/candidate/

# 5. Run the harness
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

If `python harness.py` exits with code 2, the structural gates or
preflight refused. The JSON output tells you which gate failed and why.

**A worked example is in `runs/exp-06-promote-and-tighten/`.** Read that
first.

---

## The 5-question routing ladder

```
1. No measurable incumbent?            → edge-research-harvest
2. Subjective knowledge work?          → edge-research-strategy
3. Bounded executable or running UI?   → edge-research-code
4. Auth / persistence / multi-tenant?  → edge-research-system
5. Quality floor; latency/cost target? → edge-research-performance
```

---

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

---

## What's in this repo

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

---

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

---

## Two-judge minimum for saturated rubrics

One independent judge catches defects the running session missed. **It
does NOT confirm patches closed them.** Run a second judge with fresh
context on the post-patch artifacts and confirm aggregate Δ → 0 within
±2 tolerance per scenario.

---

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

---

## License

MIT. See [LICENSE](./LICENSE).

---

## If you only remember one thing

**Don't lower the bar to make a run go green.** The methodology earns
its keep by refusing to score what hasn't been proven. If a run keeps
failing the gates, the gates are telling you something — usually that
the rubric is too easy, or that the proposed mutation isn't actually
bounded, or that you're trying to optimize something that doesn't have
a measurable incumbent yet.

When in doubt, route to `edge-research-harvest` and force yourself to
write a preflight with a hypothesis and a kill decision. Most bad
decisions come from skipping that step.