# Rubric — API perf regression

This rubric has two sections. The first is **blocking** (must pass
all of these to ship any perf change). The second is **measurement**
(must beat the incumbent on at least one to justify shipping).

## Quality gates (blocking — fail any one and revert)

```
S1: Error rate stays ≤ baseline + 0.1%
    Baseline error rate was 0.8%. Anything >0.9% fails this check.

S2: No new 5xx responses under held-out load test
    Held-out load = 1.5x production peak for 10 minutes.

S3: No functional regression on the smoke-test suite
    The smoke tests cover: auth, billing, audit log. All must pass.
```

If any of S1, S2, S3 fails, the candidate is reverted regardless
of perf gains. There is no scenario where shipping a perf win that
breaks correctness is acceptable.

## Perf measurement (must beat the incumbent on at least one)

```
S4: p95 latency under held-out load (cold cache)
    Baseline = 1,400ms. Target = <400ms.

S5: p99 latency under held-out load (cold cache)
    Baseline = 2,800ms. Target = <800ms.
```

A candidate needs to beat the baseline on S4 OR S5 (≥1 of 2) AND
pass all 3 quality gates to ship.

## Why this split

Without the explicit "blocking vs measurement" framing, a rubric
that scores 8/8 on each check treats them equally. A candidate that
gets 8/8 on S4 + S5 but 0/8 on S1 would still score 16/40. Easy to
ship by mistake. The split makes the hierarchy explicit.