# Examples — what it looks like when you actually use EdgeResearch

These are real-shape walkthroughs. Each one shows:

1. **What you typed** (the whole prompt, nothing else)
2. **What the agent came back with** (rubric, candidates, verdict)
3. **Why this matters** (what would have gone wrong without it)

You don't have to read the deep methodology to use the tool. Skim
these examples and you'll know if it's useful for the kind of work
you do.

## The four examples

| # | What you said | What it solved | Files |
|---|---|---|---|
| 01 | "A/B test the headline on my pricing page" | Subjective copy with a measurable incumbent | [→](./01-headline-test/) |
| 02 | "Make this prompt better" | A single prompt, two mutations, kept the better one | [→](./02-prompt-tune/) |
| 03 | "API got slow after the last deploy, fix it" | Performance regression with a quality floor (reverted when quality broke) | [→](./03-perf-bug/) |
| 04 | "I built a spike that works — should I keep going?" | No incumbent yet, so it routed to harvest and forced a kill decision | [→](./04-harvest/) |

## The pattern

You typed **one sentence**. The agent did the rest. You didn't have to:

- Write the rubric yourself
- Decide which metric mattered
- Generate the candidate mutations
- Score them against each other
- Justify the ship/revert with anything more than a one-liner

That's the whole point. The methodology handles the boring parts so
you can stay in the part that's actually your judgment — picking
which one sentence to type.

## If you only read one

Read [Example 01](./01-headline-test/). It shows the most common case
("should I change this copy?") and the most common outcome ("yes, but
not the one you'd hand-wave into shipping").