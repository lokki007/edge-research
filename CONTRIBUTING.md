# Contributing

Thanks for your interest in improving EdgeResearch. The methodology is
simple enough to read in an afternoon; the discipline to keep it tight
is the work.

## What this repo is for

A router + 5 specialists + frozen rubric + structural-gated harness
for the freeze / mutate / measure / decide loop on any named artifact.

## What this repo is NOT for

- A general-purpose autonomous-agent framework. (Use LangChain / CrewAI /
  Hermes Agent.)
- A product. (There is no SaaS, no CLI binary, no hosted service.)
- A technique that claims to do more than the loop says. The
  methodology is intentionally narrow.

## How to add a specialist

The five existing specialists (`-code`, `-strategy`, `-system`,
`-performance`, `-harvest`) cover the common artifact classes. Adding
a sixth is fine if the new class demands **evidence gates that the
existing specialists cannot enforce**. Examples that would qualify:

- **`-legal`** if you regularly need adversarial-holdout evidence for
  contracts (redline history, defined-term consistency, governing-law
  matching).
- **`-audio`** if you measure speech synthesis and need
  intelligibility-vs-naturalness floors with a held-out test set.
- **`-3d`** if you optimize game geometry and need collision-mesh
  equivalence, draw-call budget, and shader-compile-time gates.

Each new specialist must:

1. Live at `skills/edge-research-<name>/SKILL.md` with a `name:`
   frontmatter and a `description:` that explains when the router
   should load it.
2. Add a routing-ladder entry to `skills/edge-research/SKILL.md`
   (Question 6+).
3. Add a corresponding entry to `ALLOWED_CLASSIFICATIONS` in
   `harness.py`.
4. Add a corresponding path-existence check to `structural_rules()`
   in `harness.py`.
5. Be exercised by at least one real `runs/<name>/` example before
   the PR is merged. The experiment ledger is part of the proof.

## How to fix a structural gate

If a gate is broken (refuses a legitimate run, accepts a buggy
candidate):

1. Reproduce the broken case deterministically. Save the candidate
   file as `preflights/adv-NN-<gate-name>-broken.md`.
2. Add the structural rule that catches the failure mode. Cite the
   broken-fixture path in the inline comment so future readers can
   verify.
3. Run `harness.py` against the broken fixture; it must crash with
   exit 2 and the new gate in `blocking_failures`. Save the JSON
   output as `outputs/exp-NN-gate-fix.md`.
4. Add a per-experiment entry to `changelog.md` and a row to
   `results.tsv` (`status: keep` once the gate works).

## How to tighten the rubric

The rubric is intentionally tight (5 scenarios × 8 binary checks = 40
points max). When it saturates (everyone scores 40/40), it's time to:

1. Add a new scenario that demands **unique reasoning** the existing
   five don't.
2. Add a **deliberately weak candidate** as a control case — if it
   scores ≥35/40 the rubric is too easy.
3. Update `evals/scenarios.md` with the new scenario. **Do NOT
   weaken the artifact to manufacture improvement.**

## How to add a reference doc

References live at `skills/edge-research/references/<name>.md` and are
loaded on demand by the router. Each reference should:

- Solve a specific failure mode the router's body references.
- Be small enough to fit in context when loaded (≤2k chars preferred).
- Include a "Reproduction recipe" section showing the exact bug the
  reference prevents.

## Code of conduct

Be precise. Disagree with the rubric, not the person. Never weaken a
gate to make a run go green. The methodology earns its keep by
refusing to score what hasn't been proven.

## License

By contributing, you agree your contributions are licensed under the
MIT License. See [LICENSE](./LICENSE).