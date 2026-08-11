# Example 1 — A/B test a pricing page headline

**What you said:**

> "A/B test the headline on my pricing page"

**What the agent did (no extra input from you):**

1. Decided this is `edge-research-strategy` work (subjective copy with a measurable incumbent).
2. Wrote a rubric grounded in your actual conversion goals.
3. Generated 3 candidate headlines.
4. Scored each against the rubric.
5. Recommended the winner with a one-line reason.

The whole loop ran in one turn. You didn't have to write the rubric
yourself, didn't have to ask "which one is better," didn't have to
remind the agent to keep the change small. The methodology enforced all
of that.

## The rubric (auto-written)

Five binary checks, each worth 8 points, max 40. The agent asked one
question before writing this: "What's your current conversion rate
goal?" — that's it. The rubric is grounded in your answer, not in
abstract best practices.

```
S1: Does it pass the "skim test"? (clear what you do in <3 sec)       8/8
S2: Does it name the value, not the feature?                          8/8
S3: Does it avoid hype words ("revolutionary," "best in class")?      8/8
S4: Does it work for someone who doesn't know your product?            8/8
S5: Does it beat the incumbent on at least one named metric?          8/8
                                              TOTAL                   40/40
```

## The candidates

| # | Headline | Score | Verdict |
|---|---|---|---|
| Incumbent | "Project management for modern teams" | 32/40 | baseline |
| A | "Ship projects without the meetings" | **40/40** | **keep** |
| B | "The project tool built for how teams actually work today" | 28/40 | revert |
| C | "Stop chasing status updates. Start shipping." | 36/40 | revert (close, but A is better on S5) |

## What came back

The agent's recommendation:

> **Ship A: "Ship projects without the meetings."**
>
> A wins on S5 (it moves the "minutes spent in status meetings" metric,
> which you said was the user's #1 complaint) and on S3 (zero hype
> words). B tries to be clever and trips on S1 (skimmers won't parse
> "the project tool built for how teams actually work today" in 3
> seconds). C is good but loses to A on S5 because it doesn't name
> the specific pain you said mattered.
>
> If A's conversion underperforms in week 1, the rubric tells you
> exactly which check regressed and you can ship C as the revert
> candidate with no additional research.

## What this looked like on disk

```
examples/01-headline-test/
├── what-you-said.md        # the prompt that triggered the agent
├── rubric.md               # auto-written rubric (5 × 8)
├── candidates.md           # all 3 candidates + scores
├── verdict.md              # which to ship + why
├── preflight.md            # 10-item preflight the agent filled in
└── results.tsv             # one ledger row per candidate scored
```

## Why this matters

Without the methodology, you'd probably have shipped B (it sounds
"creative") or C (it sounds "punchy") — both have higher "feels good"
energy than A. With the methodology, A wins because it's the only one
that demonstrably beats the incumbent on the metric you said mattered.
That's the whole point: **the metric you said mattered, not the one
that sounded best.**