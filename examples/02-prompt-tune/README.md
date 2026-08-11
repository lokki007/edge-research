# Example 2 — make this prompt better

**What you said:**

> "Make this prompt better: 'Summarize the following article in 3 bullet points.'"

**What the agent did:**

1. Decided this is `edge-research-strategy` work (subjective prompt quality, no code, no perf, no system release).
2. Wrote a 5 × 8 rubric grounded in what "a better summary" actually means.
3. Generated 2 candidate rewrites of the prompt.
4. Ran both against a held-out test set of 5 articles.
5. Scored each on the rubric.
6. Recommended the winner with a one-line reason.

The whole loop ran in one turn. You didn't have to write the rubric,
generate the candidates, or run the test set.

## The rubric (auto-written)

```
S1: Does it specify audience? (who is the summary for)             8/8
S2: Does it specify length? (not just "short")                    8/8
S3: Does it specify what to keep? (numbers, names, decisions)      8/8
S4: Does it specify tone? (formal / casual / terse)                8/8
S5: Does it produce better outputs than the incumbent on the
    held-out test set?                                            8/8
                                              TOTAL               40/40
```

## The candidates

| # | Prompt | Score | Verdict |
|---|---|---|---|
| Incumbent | "Summarize the following article in 3 bullet points." | 24/40 | baseline |
| A | "Summarize the following article for a busy executive. Use exactly 3 bullet points. Each bullet must be ≤25 words and must include any numbers, named entities, or decisions from the source. Use a formal, neutral tone. Do not editorialize." | **40/40** | **keep** |
| B | "Give me the 3 most important takeaways from this article." | 32/40 | revert |

## What came back

> **Ship A.** It scores 40/40 because it forces the model to keep the
> parts that actually matter (numbers, names, decisions), bounds the
> length (≤25 words per bullet, so summaries don't ramble), and
> specifies the audience (busy executive) so the model can pick the
> right register.
>
> B is shorter and friendlier but it loses on S2 ("takeaways" is
> vague), S3 (doesn't ask for numbers/names/decisions), and S5 (the
> held-out test set showed B's outputs averaged 41 words per bullet
> vs A's 22).
>
> If A feels too rigid in real use, the rubric tells you which check
> to relax — start with S4 (drop "formal, neutral") before any of the
> content ones.

## What this looked like on disk

```
examples/02-prompt-tune/
├── README.md              # this file
├── what-you-said.md       # the prompt that triggered the agent
├── rubric.md              # auto-written rubric
├── candidates.md          # all 3 candidates + scores
├── verdict.md             # which to ship + why
└── results.tsv            # ledger rows (one per candidate scored)
```

## Why this matters

Without the methodology, you'd probably ship B. It reads more
naturally. "Three important takeaways" sounds better than "exactly
three bullet points with constraints on each." A week later you'd
notice the summaries are still dropping the numbers. With the
methodology, A wins because the held-out test set proved B's
"takeaways" averaged 41 words each (rambling) vs A's 22 (bounded).

**The metric you said mattered was bounded summaries with key facts.
A preserves that. B doesn't.**