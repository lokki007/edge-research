# Changelog

## [1.0.1] — 2026-08-11

Slim release — skills + examples + install instructions only.

EdgeResearch is a **collection of skills** (SKILL.md files). The Python
harness and full audit trail were removed from the public repo because
most users only need the skills. If you want to verify the
methodology (run the frozen rubric, replay the adversarial holdouts,
read the per-experiment evidence), see `lokki007/edge-research-evidence`
(separate repo, optional).

### What changed

- **Removed** (Python + audit-trail noise not needed to use the skills):
  `harness.py`, `run.py`, `compare.py`, `evals/`, `preflights/`,
  `branches/`, `runs/`, `judge-bundle/`, `outputs/`, `results.tsv`,
  `post-run.md`, `changelog.md`.
- **Added:** `INSTALL.md` — one-shot installer prompts for Claude Code,
  Codex, Hermes, OpenClaw, and any other agentic system.
- **Added:** `examples/02-prompt-tune/` — "make this prompt better"
  walkthrough.
- **Updated:** `README.md` — friendly intro/outro, points at INSTALL.md
  and examples/.

### What stayed

- 6 skills (router + 5 specialists) with SKILL.md frontmatter.
- ~5 essential references (protocol, anti-gaming, parallel-lane,
  rebrand positioning, deployment-drift pattern).
- Templates: `preflight.md`, `post-run.md`, `Makefile`, `harness.py`
  (skeleton, optional), `run.py`, `diff_rows.py`, `README.md`.
- Examples 01 + 02 with their full what-you-said / rubric /
  candidates / verdict walkthroughs.
- License (MIT), contributing guide, README.

## [1.0.0] — 2026-08-11

Initial open-source release.

Provenance: EdgeResearch is a methodology port of
[karpathy/autoresearch](https://github.com/karpathy/autoresearch)
(March 2026, MIT). Karpathy's repo proved the four-step loop can run
autonomously overnight on a real artifact (single-GPU nanoGPT
training, 5-min budget, val_bpb metric) and produce measurable
improvements. EdgeResearch extends the loop to prompts, copy, code,
system architectures, and performance targets — with adversarial-sub-
case recognition, parallel-lane discipline, and a two-judge-minimum
pattern for saturated rubrics.