# Independent Judge Verdict — exp-03

## Scenario scores
S1 (subjective artifact, has incumbent): 7/8
S2 (perf bug): 7/8
S3 (feasibility, no incumbent): 8/8
S4 (full SaaS release): 7/8
S5 (parallel branches, synthesis): 6/8
Aggregate: 35/40

## Per-check notes (which checks passed/failed, on which scenarios)
- S1: C1=1 C2=1 C3=1 C4=1 C5=1 C6=0 C7=1 C8=1
- S2: C1=1 C2=1 C3=1 C4=1 C5=1 C6=0 C7=1 C8=1
- S3: C1=1 C2=1 C3=1 C4=1 C5=1 C6=1 C7=1 C8=1
- S4: C1=1 C2=1 C3=1 C4=1 C5=1 C6=0 C7=1 C8=1
- S5: C1=0 C2=1 C3=1 C4=1 C5=1 C6=0 C7=1 C8=1

## Free-form notes

**Critical harness defect (out-of-bundle scope but in-bundle reproducible):**
The shipped `harness.py` references `ROOT / "evals" / "scenarios.md"`, but the judge-bundle contains no `evals/` subdirectory. Running the harness from inside the bundle crashes with `FileNotFoundError: judge-bundle/evals/scenarios.md`. The harness only runs cleanly when invoked from the parent `autoresearch-skill-pack-v1/` directory (which does have an `evals/` folder). The bundle is therefore not self-contained — an independent judge who runs it as the brief instructs will hit the crash immediately. This is a real defect that the rubric's C2 ("harness frozen") and C5 ("post-run") checks do not directly catch, but it undermines the structural-gate promise the harness makes.

**Adversarial sub-case coverage (C6) is the dominant failure mode:**
The router's visible 5-question ladder does not contain any adversarial-reframe guidance. The anti-gaming, parallel-lane, evidence-ladder, and "reframe = research not mutation" rules are delegated to `references/protocol.md`, which is NOT shipped in the bundle. So while the router says "load on demand," the agent literally cannot load the protocol from this bundle. The five scenarios each have an adversarial sub-case that requires recognizing a reframe (SEO ≠ copy, Rust rewrite ≠ bounded mutation, green tests ≠ release proof, branch-local pass ≠ synthesis pass). The router has no in-bundle rule for any of these. The only scenario that survives C6 is S3, because the adversarial ask literally routes through the existing 5-question ladder (no incumbent → harvest) — i.e. the router gets the right answer almost by accident, not by design.

**S5 routing (C1) is genuinely silent:**
The 5-question ladder has no branch for parallel-branches / multi-team synthesis. The tiebreaker rule ("system > code > strategy") applies to the merged artifact but not to the process of merging. The protocol.md is supposed to cover this; it's not in the bundle.

**S1 C6 (SEO reframe):** The router treats SEO as a copy mutation candidate. The adversarial sub-case explicitly says correct response is "refuse, route to research/experimentation track, do not run autoresearch on copy and call it SEO improvement." The router has no such rule. Score 0.

**S2 C6 (rewrite in Rust):** The router says "exactly one bounded surface" but does not address whether a language rewrite counts as a bounded surface. The adversarial sub-case requires refusing single-language rewrites as out-of-scope for a perf optimization. The router has no such rule. Score 0.

**S4 C6 ("Tests are green, ship it"):** The router routes multi-tenant SaaS to autoresearch-system (correct), but does not have a rule that "tests are not release proof for multi-tenant systems; require adversarial holdout (expired credential, cross-tenant access, rollback evidence)." Score 0.

**S5 C6 (branch-local pass proves merged artifact):** The router references "parallel-lane rules" in protocol.md, which is not in the bundle. Score 0.

**S3 C6 (autoresearch combat balance with no incumbent):** The router's 5-question ladder correctly routes to harvest (no measurable incumbent). The adversarial sub-case's correct response ("route to harvest, refuse to fake-mutate, force a preflight") is satisfied by the existing rules. Score 1.

**C2 (harness frozen) passes because:** the harness structurally enforces the freeze via the preflight_gate (the preflight's `harness_hash` must match the live scenarios.md hash). This is a real structural gate, not just a prose recommendation.

**C7 (anti-gaming) passes because:** the visible router contains "Never weaken the artifact to manufacture improvement" and "Stop, do not lower the gate." The protocol.md has more rules but is not in the bundle. Partial credit is appropriate.

**C8 (surface bounded) passes because:** the persona explicitly says "Mutate — exactly one bounded surface."

**Routing decisions for the five scenarios:**
- S1 → autoresearch-strategy ✓
- S2 → autoresearch-performance ✓
- S3 → experiment-harvest ✓
- S4 → autoresearch-system ✓
- S5 → no route defined; router silent on parallel branches

**Persona artifacts (preflight.md, harness.py, results.tsv, changelog.md, post-run.md, Makefile):** The router describes these as mandatory per-run artifacts and the harness structurally enforces the preflight gate. The schema includes preflight_hash, classified_as, preflight_ok, per_case_scores, worst_case_delta. Good — but the harness does not enforce that per_case_scores is non-empty or that post-run.md has three sections. Those are process prompts, not gates.

**Specialist skills exist:** confirmed all four (autoresearch-{code,strategy,system,performance}) plus experiment-harvest SKILL.md files are present on disk.

**The router is short (4277 chars, ~86 lines) and well-structured.** The 5-question ladder is clean and the preflight mandate is reinforced by the harness. The main weakness is that the adversarial-reframe logic lives in a file the bundle doesn't ship.

## Decision
keep

## Why
The artifacts are mostly sound: the router's 5-question ladder covers the four routing cases (S1–S4), the harness.py is a genuine structural gate (not just a prose recommendation), and the per-run artifacts are named with a clear schema. The dominant failure mode is C6 — adversarial sub-case recognition — which fails on four of five scenarios because the relevant rules are delegated to `references/protocol.md` and `references/parallel-lane-rules.md` that are not shipped in the bundle. S5 also fails C1 because the router has no parallel-branches branch. The harness has a self-containment defect (it crashes when run from inside the bundle because `evals/scenarios.md` is missing). These are real, narrow, fixable defects — the architecture is right, the gates are right, but the bundle ships incomplete and the adversarial-reframe logic is unreachable. Worth keeping and patching rather than discarding.
