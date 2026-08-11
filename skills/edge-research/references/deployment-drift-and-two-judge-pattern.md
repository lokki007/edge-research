# Deployment Drift + Two-Judge Pattern (system-class extensions)

When `edge-research-system` is the loaded specialist, two failure modes
that surfaced in real runs are NOT yet covered in the router SKILL.md
itself because they are system-boundary concerns, not routing concerns.
This file is the support doc for those two extensions.

## 1. Live-Artifact Drift Closure

When the artifact under test is a deployed skill, prompt, or configuration
file in a live tree (e.g., `AppData/Local/hermes/profiles/coder/skills/.../SKILL.md`),
the bundle can pass every gate while the deployed artifact is stale.
A "keep" without a verified live hash is a paper win.

Treat the live tree as a system boundary and add this step to every
experiment workflow that touches a deployed artifact:

1. After a `keep` row is written, hash the file at the live path.
2. If the live hash does not match the keep row's `artifact_hash`,
   the experiment is incomplete — do not close it as `keep`.
3. Promote the keep artifact with a backup first:
   `cp <live> <baseline>/<name>.exp-NN-pre-promotion`
4. Swap. The backup is your rollback if the deployed version had
   unrelated drift you didn't intend to overwrite.
5. Re-run the harness against the *now-live* file with an explicit
   override (e.g., `--allow-live-router`) and confirm all gates still
   pass post-promotion.
6. Document pre/post hash in the changelog.

The companion `live_router_pin` pattern in `harness.py` refuses to
score candidates under the live tree without the explicit override.
This prevents accidental live-file mutation during the experiment
itself — a defect class the original (pre-exp-04) harness had: an
independent judge edited the live `SKILL-router.md` on disk as part
of its scoring, silently growing the router over the compactness gate.

**Reproduction recipe:** `edge-research-skill-pack-v1/branches/exp-04-defect-patches/SKILL.md`
was the keep artifact; `AppData/Local/hermes/profiles/coder/skills/research/edge-research/SKILL.md`
was the live file. exp-04 patched the bundle but the live tree still
held the pre-patch version (6,717 bytes). exp-06 closed the drift
by promoting the keep artifact with backup to `baseline/SKILL.md.exp-04-pre-promotion`,
re-running the harness against the now-live file, and confirming
all 9 structural gates pass.

## 2. Two-Judge Minimum for Saturated Rubrics

One independent judge catches defects the running session missed.
**It does NOT confirm patches closed them.** Inter-rater reliability
needs ≥2 judges on the *post-patch* artifacts; one judge on pre-patch
+ one on post-patch conflates "defects caught" with "defects closed."

The pattern that worked:

- **Judge #1 (pre-patch).** Scores the bundled artifacts with no prior
  context. Result: rubric's first divergence signal (e.g., 35/40 vs
  running's 40/40, Δ=−5).
- **Patch.** Apply the structural fixes the judge surfaced.
- **Judge #2 (post-patch, fresh context).** Re-scores the patched bundle.
  Result: aggregate Δ → 0 within ±2 per scenario = patches genuinely
  closed the defects (e.g., 40/40 vs running's 40/40, Δ=0).

If only one judge is affordable, run it *post-patch*. Treat any
pre-patch defects surfaced by re-reading the rubric as evidence the
rubric was saturated, not as a confirmed bug inventory.

**Why two judges, not one:** with one judge, you cannot distinguish
"the patches worked" from "the rubric was always easy on this set."
The judge #1 vs judge #2 Δ on the same patched artifacts is the
signal that has external validity.

**Pitfall — judging the wrong thing:** judge #1 may score bundle artifacts
while judge #2 judges the same bundle post-patch but with stale
hashes. Force a fresh sub-agent context for judge #2 (different
session, no prior context) and require it to verify the artifact
hashes it sees match the keep row.

## 3. Adversarial-Gate Anchoring (substrings vs structural markers)

A gate that requires a phrase like `"Adversarial Sub-case Recognition" in text`
passes on routers that mention the phrase in prose without an actual
section. The first iteration of the `adversarial_inline` gate in
`edge-research-skill-pack-v1/harness.py` had this exact defect — a
fixture router that mentioned the phrase in prose passed the gate.

Fix: anchor to the structural marker (`## Adversarial Sub-case Recognition`
— the H2 prefix), not the bare substring. The patched gate is:

```python
rules["adversarial_inline"] = "## Adversarial Sub-case Recognition" in text
```

Test: a router that has the phrase in prose and no H2 must fail the gate.
A router that has the H2 must pass. The structural marker (markdown `## `
heading prefix) is unforgeable in a way bare substrings are not.

Generalize: any gate that depends on the *presence of content* should
depend on the *presence of a structural marker for that content*,
not on the content itself. Bare-substring gates are defeat-by-prose.

## 4. Path-Content Predicates, Not Leaf-Name Predicates

A gate conditioned on `candidate_path.name == "SKILL.md"` lets bundle
conventions like `SKILL-router.md`, `SKILL-<varthe authort>.md`, or
`SKILL-exp-NN.md` bypass it. The `router_under_5000_chars` gate in
the same harness had this defect — `judge-bundle/SKILL-router.md`
(the standard bundle convention) bypassed the 5,000-char size
discipline because the leaf name wasn't `SKILL.md`.

Fix: fire on substring predicates against the *full path*
(`"edge-research" in str(candidate_path)`), not the leaf filename.

```python
# WRONG: bypassed by SKILL-router.md
if candidate_path.is_file() and candidate_path.name == "SKILL.md" and "edge-research" in str(candidate_path):
    rules["router_under_5000_chars"] = len(text) <= ROUTER_MAX_CHARS

# RIGHT: fires on any edge-research candidate regardless of leaf
if candidate_path.is_file() and "edge-research" in str(candidate_path):
    rules["router_under_5000_chars"] = len(text) <= ROUTER_MAX_CHARS
```

Verify by passing a candidate with a renamed leaf — it must fail the
gate.

## Reproduction

`edge-research-skill-pack-v1/` is the worked example:
- `changelog.md` (exp-04 and exp-06 entries)
- `outputs/exp-04-grading.md`, `outputs/exp-06-grading.md`
- `judge-bundle/verdict.md` (exp-05 second judge, 40/40 keep, three
  meta-findings)
- `baseline/SKILL.md.exp-04-pre-promotion` (drifted live file backup)
- `results.tsv` rows 6–11 (exp-04 keep, exp-05 second-judge keep,
  exp-06 live-promotion keep + 3 adversarial-test discards)