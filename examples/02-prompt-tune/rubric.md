# Rubric — prompt tune

5 scenarios × 8 binary checks. Max 40 points.

```
S1: Does it specify the audience? ("for a busy executive",
    "for a 10-year-old", "for a developer", etc.)

S2: Does it specify length? Not just "short" — exact bullets, exact
    word count, exact sentence count, or exact paragraph count.

S3: Does it specify what to preserve? Numbers, named entities,
    decisions, dates, quotes — anything the model would otherwise
    drop because they're "less fluent."

S4: Does it specify tone? Formal / casual / terse / playful.
    Even "neutral" counts as a tone.

S5: Does it produce better outputs than the incumbent on the held-out
    test set? (The agent runs the test set automatically.)
```

## Scoring

Each scenario is 8 points. A candidate needs ≥35/40 to ship.

If the agent can't produce a held-out test set (e.g., no articles
to test against), it must flag S5 as unmeasurable and refuse to
ship on ≤35/40 alone — it needs S5 ≥6/8.