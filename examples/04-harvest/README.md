# Example 4 — I built a spike, should I keep going?

**What you said:**

> "I built a thing that works on my laptop. Should I keep going?"

**What the agent did:**

1. Recognized this as `edge-research-harvest` — **no measurable
   incumbent** means the freeze/mutate/measure/decide loop doesn't
   apply yet. Optimization is premature.
2. Refused to "score" the spike against a baseline that doesn't exist.
3. Forced a preflight with a hypothesis, a measurement, and a kill
   condition.
4. Came back with one of three outcomes: **keep going**, **pause and
   gather data**, or **kill**.

The whole loop ran in one turn. You didn't have to remind the agent
that you can't A/B test against a thing that doesn't have a
measurable outcome yet.

## The preflight (auto-written)

```
classified_as: harvest
classification_rationale: no measurable incumbent — premature to optimize
specialist_loaded: edge-research-harvest

HYPOTHESIS (what you believe):
  "Users will sign up for this if it works."

MEASUREMENT (what would prove it):
  ≥ 10 paying users in 30 days, OR
  ≥ 3 "I'd pay for this" emails from non-friends in 14 days, OR
  a credible founder saying "I would have used this last week"

KILL CONDITION (when to stop):
  None of the above are met in 60 days.

GO/NO-GO DECISION (based on what you've seen so far):
  ...
```

## The three possible outcomes

The agent picks one:

### Outcome A: Keep going

> **Keep going.** You have evidence of demand (10+ users in 2 weeks,
> or 3 "I'd pay" emails, or a credible founder endorsement). Move
> to edge-research-strategy next: pick the artifact with the worst
> user feedback, freeze a rubric, run the loop.

### Outcome B: Pause and gather data

> **Pause.** You have *some* signal but not enough to commit. Spend
> 2 weeks doing user interviews (5 minimum), collecting the
> measurement above, and re-deciding. Don't build more features
> yet.

### Outcome C: Kill

> **Kill.** None of the measurement criteria are met after 60 days
> of trying. Archive the code. Write a 1-page post-mortem:
> what you thought users wanted, what they actually wanted, and
> the closest existing solution that does what they want. Move on.

## What came back (in this example: Outcome B)

> **Pause and gather data.** You've shown the spike works on your
> laptop, but you don't have any signal yet that anyone else wants
> it. The methodology says: don't build more, go talk to people.
>
> Specifically:
> - Email 10 people you don't know well who might want this.
> - Show them the spike. Don't pitch — ask "would you use this?"
> - If 3+ say yes without prompting, move to Outcome A (keep going).
> - If 3+ say no or "no, but I'd use X", archive the spike and write
>   the post-mortem.
> - Otherwise, do another 2 weeks of interviews and re-decide.

## What this looked like on disk

```
examples/04-harvest/
├── README.md              # this file
├── what-you-said.md       # the prompt that triggered the agent
├── preflight.md           # hypothesis + measurement + kill condition
├── outcome.md             # which of A/B/C the agent picked + why
└── results.tsv            # ledger row (status: harvest, no score)
```

## Why this matters

This is the case most projects get wrong. You build a thing. It
works. You think "I'll just polish it and ship it." Three months
later you've spent $50K and 200 hours on a thing nobody wanted.

The edge-research-harvest specialist **refuses to optimize before
demand exists**. It forces you to write down what "demand" would
look like, what measurement would prove it, and what signal would
make you kill the project. Most projects never write those down
and end up building forever.

If your spike is in week 1 of existence and you have 0 users →
Outcome B (pause and gather data) is the default. If your spike has
been around for 60 days with 0 traction → Outcome C (kill) is the
correct verdict, even though it stings.

## The one-line takeaway

**You can't A/B test against a thing that doesn't have users yet.**
The methodology catches this BEFORE you spend three months polishing
a spike nobody wants.