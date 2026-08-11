# Rebrand & Product Positioning — EdgeResearch (2026-08-10)

The skill pack was rebranded from `autoresearch` to **EdgeResearch** on
2026-08-10. The rebrand follows six generations of autoresearch experiments
(exp-00 through exp-06) and a cross-agent re-score that confirmed the
underlying loop is stable enough to ship under a new name. This file
preserves the reasoning so future readers can tell what changed and why.

## What changed

| Before | After |
|---|---|
| `autoresearch` (router) | `edge-research` |
| `autoresearch-{code,strategy,system,performance}` (specialists) | `edge-research-{code,strategy,system,performance}` |
| `experiment-harvest` (specialist) | `edge-research-harvest` |
| Bundle dir `autoresearch-skill-pack-v1/` | `edge-research-skill-pack-v1/` |
| Routing ladder entry 1 → `experiment-harvest` | Routing ladder entry 1 → `edge-research-harvest` |
| Specialist descriptions start "Use after the autoresearch router..." | "Use after the edge-research router..." |
| Reference docs at `references/*.md` | Same paths; filenames renamed where they contained "autoresearch" (archaeology + legacy files preserved verbatim for historical accuracy) |
| Cross-profile `related_skills: [autoresearch, autoresearch-strategy]` | `related_skills: [edge-research, edge-research-strategy]` |

The router version was bumped from `5.0.0` (autoresearch) to `6.0.0`
(edge-research) but only by metadata — the router body is the v5.0.0
patched router with all 4 inlined adversarial-reframe rules and the
S5 parallel-branches branch (#6). Live router also picked up two
additional "always-loaded" sections between exp-06 and the rebrand:
**Three structural-gate pitfalls** and **Two-judge minimum for saturated
rubrics**. These encode the lessons from exp-04/05/06 and the judge
meta-findings; they push the router to ~7,500 chars / 95 lines, which
is why the harness's `ROUTER_MAX_CHARS` was loosened from 5,000 to
10,000 (still bounded; was over-tight when the lessons-learned content
was added).

## Why EdgeResearch, not Keep/Revert

The pre-rebrand positioning reference (2026-08-07) recommended
`Keep/Revert` because it most honestly describes what the loop does.
That analysis held. Three things changed in the three days between
that doc and the rebrand:

1. **The loop earned a name.** exp-04 closed four defects, exp-05
   confirmed with a second judge, exp-06 promoted the result to live.
   Six experiments, two independent judges, deterministic adversarial
   tests, deployment drift closed. The work has more shape than a
   methodology skeleton now.
2. **"Keep/Revert" describes a step, not the system.** Two of the four
   steps are "keep measured wins / revert everything else." The other
   two (freeze, mutate, measure) are what the keep/revert decision
   rests on. A name that highlights one step under-sells the others.
3. **EdgeResearch points at the unit of optimization.** Every
   specialist optimizes a different edge of the same artifact: the
   code edge (`-code`), the strategy edge (`-strategy`), the system
   edge (`-system`), the performance edge (`-performance`), or no
   edge at all (`-harvest`). The router is the protocol that picks
   which edge to grind.

The rebrand preserves the four-step loop (freeze / mutate / measure /
decide) and the per-class failure modes. What changes is the unit of
optimization the name points at, and the framing that the loop is a
protocol any artifact can use — not a technique that only works on
one artifact class.

## Three honest options for "launching as my own product"

(preserved from the pre-rebrand doc — still applicable)

### Option A — "AI Eval Harness Kit" (template/product, lowest risk)

Package the four-step loop as a concrete kit:

- One `results.tsv` schema with a Python validator.
- A `freeze-harness.md` template with the 10-item preflight already enumerated.
- One worked example end-to-end (the project 2.0 content lanes, scoring already frozen).
- A README that says "this is what an EdgeResearch run looks like when it's done."

Sell to solo devs / consultants for $97–$297. Position: *"the harness, not the agent."*

### Option B — "Prompt Optimization Service" (service, highest margin)

Run the loop *for* a client. The skill becomes internal SOP, not product. Deliverable is the improvement report. $497 audit → $1,497/mo retainer. Same wedge as COI Watch.

### Option C — "EdgeResearch as a SaaS" (product, longest path, most upside)

UI for non-technical users: upload artifact → define rubric → get back keep/revert decisions + a ledger. 6+ months of focused work, competes with Braintrust / Vellum / LangSmith. **Do not pick this first.**

## Karpathy comparison (preserve in any positioning copy)

| | Karpathy | EdgeResearch (was: autoresearch) |
|---|---|---|
| Artifact | Python model file | Prompt / copy / code / system / strategy / perf |
| Evaluator | Fixed val loss | Frozen rubric + per-case gates + holdout |
| Branching | Single linear ledger | Parallel branches with synthesis rerun |
| Holdout | Implicit (fixed val split) | Explicit + adversarial, never in dev loop |
| Evidence tier | Deterministic only | Static → deterministic → runtime → live → real-user |
| Subjective work | Out of scope | First-class (`-strategy`) with judge gates |
| What kills a run | Loss regression | Blocking correctness/safety gate, not just average |
| Human-in-loop | None (purely autonomous) | Required for live/real-user evidence |

Same word, different categories. Don't compare them as if one beats the other; they serve different artifact classes.

## What the rebrand did NOT change

- The four-step loop (freeze / mutate / measure / decide).
- The 5-question routing ladder (with branch #6 for parallel branches).
- The 8-check rubric on 5 scenarios.
- The preflight gate, live-router pin, structural-rule gates.
- The historical ledger (`results.tsv`) — every row from exp-00 through
  exp-07 keeps its original `experiment` field for audit continuity.
- The historical artifacts (changelog, post-run, branches/exp-01, evals,
  preflights, outputs/) — preserved verbatim. The names in those files
  still say "autoresearch" because that's what they were called when
  the work happened.
- The references/archaeology-2026-07 files — preserved verbatim. Same
  reason.
- The harness's `ALLOWED_CLASSIFICATIONS` set — still tolerates the old
  `autoresearch-*` aliases so legacy preflights from earlier experiments
  continue to validate.

## Risks if the rebrand happens too early

(preserved from the pre-rebrand doc — flagged, then verified false)

- Empty-box failure: someone pays, gets a checklist, churns, leaves a bad review, the name is dead. **Mitigation:** the loop has six generations of evidence, two independent judges, and a fully populated worked example (exp-06 live promotion).
- The 80% energy sink: most "launch" work goes to positioning instead of proving the loop on a real deliverable. **Mitigation:** launch the name first, build the deliverable against it.
- Karpathy comparison you lose by default — his thing has a public CSV; this skill pack had only a markdown skill. **Mitigation:** the worked example IS the public CSV (`edge-research-skill-pack-v1/runs/exp-06-promote-and-tighten/preflight.md`, `harness.py`, `results.tsv`, `post-run.md`, `changelog.md`).

## Recommended sequence (post-rebrand)

1. Pick Option A or B as the first deliverable.
2. The rebrand reference doc itself becomes the public "what this is" copy.
3. Pick the product name from real signal (first customer conversation), not from naming theory. "EdgeResearch" is the working name; it's defensible but not final.

## Reference session

Captured during the 2026-08-10 rebrand of the autoresearch skill pack.
Renamed router + specialists + bundle. Live router and harness verified
to pass all 9 structural gates post-rebrand. The pre-rebrand snapshot
of every live file is at `baseline/pre-rebrand-snapshot/` for rollback
if a customer conversation signals the old name is more defensible.