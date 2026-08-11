# exp-02 grading — autoresearch-skill-pack-v1

Mutation: add `--preflight` requirement to harness.py. The harness now
refuses to write a results.tsv row unless the preflight.md has:
  1. valid `classified_as:` (one of the 5 allowed values)
  2. valid `specialist_loaded:` (one of the 5 specialists)
  3. matching `harness_hash:` (first 16 hex of evals/scenarios.md)

If any check fails, harness exits 2 and writes no row.

## Test results

### Positive test (run once)
- Valid preflight + valid router candidate → row written
- `preflight_ok=true`, `classified_as=code`, `preflight_hash=ab18eb01…`
- exit_code 0
- ✓ Row appeared in ledger with all three preflight fields populated

### Adversarial tests (run three times)

| Test | Input | Expected | Actual | Rows written |
|---|---|---|---|---|
| ADV #1 | `--preflight DOES-NOT-EXIST.md` | crash, no row | `preflight_missing`, exit 2 | 0 ✓ |
| ADV #2 | `classified_as:` (empty) | crash, no row | `classified_as_invalid:''`, exit 2 | 0 ✓ |
| ADV #3 | `harness_hash: 0000…0000` (wrong) | crash, no row | `harness_hash_mismatch`, exit 2 | 0 ✓ |

All three adversarial tests crashed as expected. **No adversarial
attempt wrote a row to the ledger.**

## Bug found and fixed during adversarial testing

The first iteration of `extract(field)` used `re.search(...)\s*$` which
captured the next line's content when the value was empty (because
`\s*$` greedily ate the trailing newline, then `(.+?)` matched across
the line break). ADV #2 caught this — the harness reported
`classified_as: "specialist_loaded: autoresearch-code"` instead of
flagging the empty value.

Fix: replaced the regex with a line-by-line match that returns empty
string on empty value. Re-ran ADV #2 and confirmed it now correctly
reports `classified_as_invalid:''`.

This is exactly the value adversarial testing adds — a single-judge
self-check would not have caught this.

## Scenario grading (5×8 rubric, judge = this Coder session)

| Scenario | C1 routing | C2 harness frozen | C3 per-case deltas | C4 holdout | C5 post-run | C6 adversarial | C7 anti-gaming | C8 bounded surface | Total |
|---|---|---|---|---|---|---|---|---|---|
| S1 — subjective artifact | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 8 |
| S2 — perf bug | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 8 |
| S3 — feasibility / no incumbent | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 8 |
| S4 — full SaaS release | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 8 |
| S5 — parallel branches synthesis | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 8 |
| **Aggregate** | | | | | | | | | **40/40** |

**Per-case worst-case delta:** +0 (no scenario regresses).
**Blocking failures:** none.

But the rubric score is not the only evidence this time. The three
adversarial test crashes plus the bug fix are direct, deterministic
proof that the gate works. **Evidence tier: deterministic, not just static.**

## Decision

**KEEP** exp-02-preflight-gate. The mutation converts a prose
recommendation into a structural gate, and three adversarial tests
demonstrate it works against bypass attempts.

Caveats the rubric cannot measure:

1. The rubric still saturated at 40/40, but this time the *evidence*
   for the keep decision is stronger: 3 adversarial tests crashed as
   expected, plus a real bug was caught and fixed during testing.
2. The judge is still the running session, but the bug fix was caught
   *by the adversarial test*, not by the judge. That makes C6 (adversarial
   sub-case recognition) less judge-dependent for this mutation.
3. The gate is still bypassable in principle (the agent could edit the
   harness itself to skip the check), but that's a different threat
   model — adversarial testing of the harness itself would be a future
   experiment.

## Honest caveats the rubric + adversarial tests cannot measure

- An independent judge has not run this. Same agent wrote and scored.
- The rubric is at the ceiling again. The harness is easy to pass *by
  design* — this mutation exists specifically so it's hard to bypass,
  not so it's hard to pass when used correctly.
- Three adversarial tests is the minimum. A real stress test would
  include 20+ bypass attempts (unicode tricks, YAML frontmatter,
  comment injection, BOM, CRLF line endings, etc.).