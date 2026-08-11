# Verdict — prompt tune

**Ship A:**

> "Summarize the following article for a busy executive. Use exactly 3 bullet points. Each bullet must be ≤25 words and must include any numbers, named entities, or decisions from the source. Use a formal, neutral tone. Do not editorialize."

| | |
|---|---|
| Score | 40/40 |
| Held-out test | avg 22 words/bullet, 96% preserve key facts, 100% meet length bound |
| Beats incumbent on | S1, S2, S3, S5 |
| Beats runner-up (B) on | S2 (specific length), S3 (preserve key facts) |
| Risk | Low — the prompt is more verbose but the outputs are demonstrably better |
| Revert plan | If A feels too rigid in real use, drop S4 (tone) before any of the content checks |

## What to do next

1. Replace the incumbent prompt with A in your prompt library.
2. Run 10 real articles through A. Spot-check that the summaries
   preserve the numbers/names/decisions.
3. If they do → keep A.
4. If they don't → the S3 specification isn't strong enough; tighten
   "numbers, named entities, or decisions" into an explicit checklist
   the model must follow.

## The one-line takeaway

When a prompt is "make X better," the fix is almost never a clever
word change. It's specifying the boring parts the model can't infer
from your taste: audience, length, what to preserve, tone. EdgeResearch
enforces that with a rubric so you ship a prompt that actually works
on the held-out test, not just one that sounds better to you.