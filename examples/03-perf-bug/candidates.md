# Candidates — API perf regression

## Held-out load test (10 min, 1.5x peak)

| # | Fix | p95 | p99 | Error rate | New 5xx | Smoke | S1 | S2 | S3 | S4 | S5 | Total | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| — | baseline | 1,400ms | 2,800ms | 0.8% | none | pass | n/a | n/a | n/a | n/a | n/a | n/a | baseline |
| A | Add index on `events.user_id` | **180ms** | 420ms | 0.7% | none | pass | 8 | 8 | 8 | 8 | 8 | **40** | **keep** |
| B | Switch `JSON.parse` → `simd-json` | 320ms | 610ms | 0.8% | none | pass | 8 | 8 | 8 | 8 | 8 | **40** | **keep** |
| C | Rewrite handler in Rust (PyO3) | 90ms | 180ms | **1.7%** | 12 | pass | **0** | 8 | 8 | 8 | 8 | **32** | **revert** |

## Why each candidate scored what it did

### A — Add index on `events.user_id`

The slow query was a sequential scan on `events` filtering by
`user_id`. The index drops p95 from 1,400ms to 180ms — an 8x
improvement. Error rate unchanged (the index doesn't change the
logic, only the data access path). Smoke tests pass (no functional
change).

**Why this is the right first ship:** biggest win, lowest risk,
zero code change (just a migration).

### B — Switch JSON parser

`simd-json` is ~3-4x faster than the stdlib parser for typical
workloads. Drops p95 from 1,400ms (baseline) to 320ms (after B is
applied). Error rate unchanged (parser is a drop-in). Smoke tests
pass.

**Why ship after A:** smaller win than A, and depends on the
`s simd-json` package being available in your environment. Lower-
risk dep than Rust.

### C — Rewrite in Rust via PyO3

A 16x speedup at the handler level. But: the PyO3 binding had a
known issue with `dict` serialization under high concurrency, which
manifested as a 0.9% error rate spike (0.8% → 1.7%). Quality gate
S1 fails. Even though S4 + S5 are perfect 16/16, **the candidate is
reverted.**

**Why C is reverted despite being the biggest win:** the methodology
treats quality as a hard floor, not a check you can compensate for
with perf gains. The PyO3 binding should be fixed (separate work),
not the perf-vs-quality tradeoff.

## What this would have looked like without the methodology

> "My API got slow, fix it" → agent rewrites in Rust → "16x faster!"
> → human ships → 0.9% error spike shows up in production dashboards
> 2 days later → on-call investigates → discovers the PyO3 issue →
> reverts the rewrite.

**The methodology catches this BEFORE the ship, not AFTER the
production incident.** That's the whole point.