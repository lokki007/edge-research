# What you said

> "My API p95 went from 200ms to 1.4s after the last deploy. Fix it."

# What came back

**Ship A** (add index on `events.user_id`): 1,400ms → 180ms p95, quality gates pass.

**Ship B later** (switch JSON parser to simd-json): 180ms → 320ms p95, quality gates pass.

**Revert C** (rewrite handler in Rust via PyO3): 90ms p95 but error rate 0.8% → 1.7%. Quality floor broke. Reverted.

See `verdict.md` for the full breakdown.