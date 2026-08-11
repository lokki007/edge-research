# What you said

> "Make this prompt better: 'Summarize the following article in 3 bullet points.'"

# What came back

**Ship A:**

> "Summarize the following article for a busy executive. Use exactly 3 bullet points. Each bullet must be ≤25 words and must include any numbers, named entities, or decisions from the source. Use a formal, neutral tone. Do not editorialize."

- Score: 40/40 (incumbent scored 24/40).
- Wins on S2 (specific length), S3 (forces key facts), S5 (held-out test set proved better outputs).
- Revert plan: if A feels too rigid in real use, drop S4 (tone) first.

See `verdict.md` for the full breakdown.