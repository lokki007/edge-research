# Legacy Autoresearch Import Notes

Source consulted during the session:

`C:/Users/the author/.agents/skills/autoresearch/SKILL.md`

## Preserved concepts

- Karpathy-style selection loop: freeze evals, mutate one artifact, run comparable experiment, keep/discard, log, repeat.
- Mandatory preflight: objective, exact target artifact, frozen harness, metric, five fixed test inputs, budget.
- Baseline is experiment `0`; never mutate before measuring.
- Binary evals are preferred over vibes or 1–10 scales.
- One experiment means one main hypothesis / one mutation surface.
- Parallelize scoring only; keep the mutation and keep/discard decision serialized.
- Every run should produce `results.tsv`, `results.json`, `changelog.md`, `baseline/`, `outputs/`, and `final/` artifacts.

## Session-specific reason this was added

the author asked whether an `autoresearch` skill existed, then directed lookup in the legacy `.agents` folder. The legacy skill existed but was not installed in the active Hermes `coder` profile skill library. This Hermes skill imports the class-level workflow instead of leaving it stranded in the old agents library.

## Important distinction

This `autoresearch` skill is not generic web research. It is an autonomous artifact optimization/evaluation loop. For web research swarms, use ordinary research tooling or create a separate class-level skill if that workflow becomes recurring.
