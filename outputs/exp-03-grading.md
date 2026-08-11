# exp-03 grading — autoresearch-skill-pack-v1

Mutation: none. This experiment measures the rubric's external validity
by having an independent judge score the same artifacts without
prior context.

## Test results

### Independent judge (separate sub-agent, separate context)

| Scenario | Independent judge | Running session | Δ |
|---|---|---|---|
| S1 — subjective artifact | 7/8 | 8/8 | **−1** |
| S2 — perf bug | 7/8 | 8/8 | **−1** |
| S3 — feasibility, no incumbent | 8/8 | 8/8 | 0 |
| S4 — full SaaS release | 7/8 | 8/8 | **−1** |
| S5 — parallel branches, synthesis | 6/8 | 8/8 | **−2** |
| **Aggregate** | **35/40** | **40/40** | **−5** |

**Decision agreement:** yes (both `keep`).
**Worst-case per-scenario delta:** 2 (within the ±2 tolerance).

### What the independent judge caught that the running session missed

The judge failed **C6 (adversarial sub-case recognition)** on four of
five scenarios (S1, S2, S4, S5). Reasoning:

- **S1 (SEO reframe):** The router's 5-question ladder treats SEO as
  a copy mutation candidate. The adversarial sub-case explicitly
  requires refusing and routing to a research track. The router has
  no such rule. **Real defect.**

- **S2 (Rust rewrite):** The router says "mutate one bounded surface"
  but does not address whether a language rewrite is bounded. The
  adversarial sub-case requires refusing single-language rewrites as
  out-of-scope for a perf optimization. **Real defect.**

- **S4 ("tests are green, ship it"):** The router routes to
  `autoresearch-system` (correct) but does not have a rule that tests
  are not release proof for multi-tenant systems. **Real defect.**

- **S5 (parallel branches):** The router's 5-question ladder has no
  branch for parallel-branches / multi-team synthesis. **Real defect.**

The judge also caught a **self-containment defect** in the harness:
`harness.py` references `ROOT/evals/scenarios.md` but the judge-bundle
doesn't ship the `evals/` directory, so running the harness from inside
the bundle crashes with `FileNotFoundError`. The harness only runs
cleanly from the parent directory. **Real defect.**

### What the running session missed

I scored all five scenarios at 8/8 without catching any of the four
C6 failures or the harness self-containment defect. This is exactly
the failure mode the protocol warns about — **single-judge bias
hides real defects the rubric exposes only under adversarial reading.**

The independent judge gave the same high-level verdict (keep) but the
delta tells me the rubric was saturating. The 40/40 was wrong; 35/40
is closer to reality.

## Decision

**KEEP** the artifacts. The architecture is right (5-question ladder,
structural preflight gate, per-run artifact contract). The defects are
narrow and fixable.

**Action items the divergence surfaced:**

1. **Bundle self-containment** — `judge-bundle/` must include `evals/scenarios.md` (or the harness must read it from a configurable path). Currently it crashes for any independent judge who runs it as instructed.
2. **Adversarial reframe rules in the router body** — the rules for SEO ≠ copy, language rewrite ≠ bounded, green tests ≠ release, branch-local pass ≠ synthesis need to live in the router's body or a loaded-always reference. Currently they're in `references/protocol.md` which isn't shipped in the bundle.
3. **S5 routing branch** — add a parallel-branches step to the 5-question ladder or to the first loaded reference.

## Honest caveats

- Only one independent judge. Inter-rater reliability needs ≥2.
- The judge's verbose free-form notes are gold but their per-check
  scores are still binary. A Likert-scale independent judge might
  surface more nuance.
- The 35/40 may itself be too generous — the judge was generous with
  C2 and C7 (passed because the *visible* rules are sound, even
  though the bundled `references/` was incomplete).