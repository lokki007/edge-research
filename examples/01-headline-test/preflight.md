# Preflight — pricing page headline test

```
classified_as: strategy
classification_rationale: subjective copy on a known surface with measurable incumbent
specialist_loaded: edge-research-strategy
harness_frozen_at: 2026-08-10T15:00:00Z
harness_hash: <sha256 of evals/scenarios.md>
```

## 10 items the agent filled in

1. **What am I changing?** — The H1 headline on /pricing.
2. **What's the incumbent?** — "Project management for modern teams" (live for 9 months, current conversion rate 2.1%).
3. **What's the surface boundary?** — One H1 string. No subhead, no CTA, no other copy touched.
4. **What's the success metric?** — Conversion to /signup in a 14-day window.
5. **What's the holdout?** — All traffic from non-paid search, on weekdays, US/EU timezones, ≥18y old.
6. **What scenarios am I grading against?** — 5 binary checks: skim clarity, value-vs-feature, no-hype, cold-audience comprehension, beats-incumbent-on-S5.
7. **How many candidates?** — 3.
8. **What's the gate to ship?** — ≥35/40 on the rubric AND moves a real metric, not just the rubric.
9. **What's the kill condition?** — If none of the 3 candidates score ≥35/40, ship nothing.
10. **Where does the verdict go?** — `examples/01-headline-test/verdict.md`.

## Routing decision

This is `strategy` work (subjective copy with a measurable incumbent,
no code involved, no perf claim, no system release). Routes to
`edge-research-strategy`.

If it were a code change → `-code`.
If it were a "this looks slow" perf claim → `-performance`.
If it were "tests are green, ship" → `-system` (adversarial holdout).