# Templates & Scripts

These are the runnable artifacts that turn the edge-research loop from prose into a working pipeline. Each run lives in `runs/<name>/` and copies the templates it needs.

## What's here

| Path | Purpose |
|---|---|
| `templates/preflight.md` | 10-item preflight template as headers. Fill in before row 0 is written. |
| `templates/post-run.md` | Three sections only: what improved / what didn't / real-world still unverified. |
| `templates/Makefile` | `make baseline / mutate / eval / diff / ledger` — the four core commands. |
| `templates/harness.py` | Frozen-schema row writer. No LLM in the scoring loop. |
| `scripts/diff_rows.py` | Companion to `harness.py`. Prints a single-line verdict from the last two rows. |

## Usage

```bash
mkdir -p runs/my-run/baseline runs/my-run/candidate runs/my-run/outputs
cp templates/preflight.md runs/my-run/preflight.md
# fill in preflight
cp templates/Makefile runs/my-run/Makefile
cp templates/harness.py runs/my-run/harness.py

# in runs/my-run/:
make NAME=my-run baseline
# edit one bounded surface in candidate/
make NAME=my-run eval
make NAME=my-run diff
```

If `make diff` doesn't print a single-line verdict you trust, the loop isn't done.

## Why these exist

The router SKILL.md tells the agent what to think. These files turn that thinking into four commands and a ledger row that a future agent (or a buyer) can read without re-deriving the loop.