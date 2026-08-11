# Verdict — API perf regression

**Ship A now, ship B next week, revert C.**

| | Decision | Why |
|---|---|---|
| **A** | ship now | 8x p95 improvement (1,400ms → 180ms), quality gates pass, zero code change |
| **B** | ship next week | 4x further improvement (180ms → 320ms), quality gates pass, requires dep change |
| **C** | **revert** | 16x speedup but error rate 0.8% → 1.7%; quality floor broken |

## What to do next

1. Add the `events.user_id` index. Deploy. Verify p95 ≤ 200ms in
   staging under held-out load.
2. Ship to production. Watch the dashboard for 24 hours. If error
   rate stays ≤ 0.9%, you're done with A.
3. Add `simd-json` dependency next week. Same held-out load test.
   Verify p95 ≤ 400ms.
4. File a separate ticket to fix the PyO3 binding (without changing
   the perf-vs-quality tradeoff). When that fix lands, re-run C
   against this rubric. If it now passes S1, ship it.

## The one-line takeaway

Performance work has a hard floor: quality. The
edge-research-performance specialist encodes that as a **gate** you
fail out of, not a check you can score 8/8 on. If a perf candidate
makes things faster but breaks correctness, it gets reverted —
even if the perf numbers are perfect.

If you remember nothing else from EdgeResearch, remember this: **the
fastest bug is the one you don't ship.**