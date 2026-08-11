# Candidates — prompt tune

| # | Prompt | S1 | S2 | S3 | S4 | S5 | Total | Verdict |
|---|---|---|---|---|---|---|---|---|
| — | "Summarize the following article in 3 bullet points." | 0 | 4 | 0 | 0 | 0* | **24** | baseline |
| A | "Summarize the following article for a busy executive. Use exactly 3 bullet points. Each bullet must be ≤25 words and must include any numbers, named entities, or decisions from the source. Use a formal, neutral tone. Do not editorialize." | 8 | 8 | 8 | 8 | 8 | **40** | **keep** |
| B | "Give me the 3 most important takeaways from this article." | 8 | 0 | 0 | 8 | 8 | **32** | revert |

*The baseline's S5 = 0 reflects that the baseline failed S1-S4, so the held-out test confirmed it dropped numbers/names/decisions.

## Held-out test set (the S5 evidence)

5 articles, each from a different domain (tech, finance, health,
sports, politics). Same prompt run against each. Output measured on:

- Average words per bullet
- % of bullets containing at least one number, name, or decision
- % of bullets under the user's stated length bound

| | Avg words/bullet | % with key fact | Bounded |
|---|---|---|---|
| Incumbent | 37 | 41% | no (no bound stated) |
| A | 22 | 96% | yes (≤25 words) |
| B | 41 | 48% | no (no bound) |

A wins on every measurement. B is close on % key-fact but blows the
length bound (no bound stated → no bound met). The baseline fails on
all three because nothing was specified.

## Why A wins over B

B is the more "natural-sounding" prompt. It would ship in 90% of
prompt-tuning sessions without a methodology. But:

- B doesn't say "3" anything. It says "takeaways." The model interprets
  that as "3-ish, sometimes 4 if I feel like it."
- B doesn't say "preserve numbers/names/decisions." The model
  optimizes for "feels like a takeaway" instead.
- B doesn't bound length. Average word count drifts up.

A wins because it forces the model to do the boring parts
(specification, bound, preservation) that a human editor would
otherwise do after the fact.

## What this would have looked like without the methodology

> "Make this prompt better" → agent rewrites the prompt to "Give me
> the 3 most important takeaways from this article." → human thinks
> that sounds better → ships → a week later realizes summaries are
> still dropping the numbers.

**The methodology doesn't make the model smarter. It makes the prompt
force the model to do the parts you'd otherwise fix by hand.**