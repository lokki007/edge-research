# Example 3 — API got slow after the last deploy, fix it

**What you said:**

> "My API p95 went from 200ms to 1.4s after the last deploy. Fix it."

**What the agent did:**

1. Recognized this as `edge-research-performance` work — but with a
   twist: quality (correctness, error rate) is a **hard floor**, not a
   nice-to-have.
2. Wrote a rubric where quality checks are gates you can't pass without
   meeting them, and the perf check measures whether the mutation
   actually moves p95.
3. Refused single-language rewrites ("rewrite in Rust") as out-of-scope
   for a perf optimization — that's a reframe, not a bounded mutation.
4. Generated 3 candidate fixes.
5. Measured each against the held-out load test.
6. **Reverted the candidate that improved perf but broke the error
   rate.**

The whole loop ran in one turn. You didn't have to remind the agent
that "make it faster" doesn't mean "sacrifice correctness." The
methodology enforced that.

## The rubric (auto-written)

```
QUALITY GATES (must pass all of these to ship any perf change):
S1: Error rate stays ≤ baseline + 0.1%                  8/8
S2: No new 5xx responses under held-out load test         8/8
S3: No functional regression on the smoke-test suite      8/8

PERF MEASUREMENT (must beat the incumbent on at least one):
S4: p95 latency under held-out load (cold cache)          8/8
S5: p99 latency under held-out load (cold cache)          8/8
                                              TOTAL        40/40
```

## The candidates

| # | Fix | Quality gates | Perf | Score | Verdict |
|---|---|---|---|---|---|
| — | baseline (current deployed code) | pass | 1,400ms p95 | n/a | baseline |
| A | Add index on `events.user_id` | pass | **180ms** p95 | **40/40** | **keep** |
| B | Switch from `JSON.parse` to `simd-json` | pass | 320ms p95 | **40/40** | **keep** |
| C | Rewrite handler in Rust (PyO3) | **FAIL** S1 (error rate 0.8% → 1.7%) | 90ms p95 | 32/40 (gate failure) | **revert** |

## What came back

> **Ship both A and B.** They both pass quality and move p95.
> A is the bigger win (180ms vs 1,400ms) — add the index, ship
> immediately. B is the smaller win but reduces variance — deploy
> after A stabilizes.
>
> **C is reverted.** C was 16x faster (90ms) but raised the error
> rate from 0.8% to 1.7%. The quality gate caught it. Without the
> methodology, you'd probably ship C (it "looks like" the biggest win)
> and find out about the error spike in production.
>
> If the team pushes back on C ("but it's so much faster"), the
> methodology tells you what to fix: the PyO3 binding, not the
> perf-vs-quality tradeoff. Quality stays a hard floor.

## What this looked like on disk

```
examples/03-perf-bug/
├── README.md              # this file
├── what-you-said.md       # the prompt that triggered the agent
├── rubric.md              # auto-written rubric (with quality-as-floor)
├── candidates.md          # 3 candidates + scores
├── verdict.md             # what to ship + what to revert + why
└── results.tsv            # ledger rows
```

## Why this matters

This is the single most important case the methodology catches. Most
"make it faster" tasks end up shipped with a hidden quality
regression because the perf win is easy to see and the quality
regression is hard to see until you're in production. The
edge-research-performance specialist encodes "quality is a hard
floor" as a **gate**, not a check you can score 8/8 on. If S1, S2,
or S3 fails, the candidate is **reverted** even if S4 + S5 are 16/16.

That's why the rubric has "Quality gates" and "Perf measurement" as
two separate sections. The gates are blocking. The measurements
aren't.