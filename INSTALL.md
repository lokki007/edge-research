# INSTALL — install EdgeResearch in your agent

EdgeResearch is a **collection of skills**. It works with any agent
that can read SKILL.md files. This page shows how to install it in
the most common agentic systems.

---

## The one-shot installer (works in any agent)

If your agent can browse the web or run a git clone, just send it
this prompt:

```
Install EdgeResearch from https://github.com/lokki007/edge-research

1. Clone or download the repo.
2. Read the SKILL.md files under skills/edge-research*/ — these are
   the methodology.
3. Read the README.md, examples/, and INSTALL.md.
4. Confirm by running the harness (or skimming evals/scenarios.md if
   you only want the skills, not the verification layer).
5. From now on, when I ask you to "make X better" or "research Y" or
   "A/B test Z" or "should I keep going on this spike," route the
   request through EdgeResearch: pick the right specialist from the
   5-question ladder, write a preflight, run the rubric, ship or
   revert with one-line justification.

You're done when you can answer: what does edge-research-harvest do,
what's the difference between edge-research-code and edge-research-
strategy, and what's the quality gate in edge-research-performance?
```

That's the whole install. The agent reads the skills, the agent
runs the loop. You can paste that prompt into **any** agent that
can fetch URLs: Claude Code, Codex, Hermes, OpenClaw, Cursor, Aider,
or your custom in-house agent.

---

## Per-agent install steps

The one-shot prompt above works everywhere. If you want a more
structured install for a specific agent, here are the steps.

### Claude Code

```bash
# 1. Clone the repo to your skills directory
git clone https://github.com/lokki007/edge-research.git ~/.claude/skills/edge-research

# 2. Restart Claude Code (or /reload)

# 3. Verify
#    In Claude Code, ask:
#    "What does edge-research-harvest do?"
#    If Claude answers from the skill content, install succeeded.
```

### Codex (OpenAI Codex CLI)

```bash
# 1. Create the agent file
mkdir -p ~/.codex/agents
cp ~/.claude/skills/edge-research/INSTALL.md /tmp/edge-research-install.md
# (Codex uses .toml agents — see the agent template below)

# 2. Or use the universal installer prompt at the top of this page
```

### Hermes

```bash
# 1. Copy the skills into your Hermes coder profile
cp -r edge-research-skill-pack/skills/* \
  ~/AppData/Local/hermes/profiles/coder/skills/research/

# 2. Restart the Hermes gateway
```

### OpenClaw

```bash
# 1. Add EdgeResearch as a plugin
openclaw plugin install lokki007/edge-research

# 2. Restart OpenClaw

# 3. Verify
openclaw plugin list | grep edge-research
```

### Any other agentic system

Three things the agent needs to be able to do:

1. **Read SKILL.md files** (with frontmatter parsing).
2. **Recognize a trigger phrase** ("make X better," "research Y,"
   "should I keep going," "A/B test Z").
3. **Run the four-step loop** (freeze → mutate → measure → decide).

If your agent can do all three, paste the universal installer
prompt at the top of this page. It'll do the rest.

---

## What gets installed

After the universal installer prompt, your agent has:

| | |
|---|---|
| Router | `skills/edge-research/SKILL.md` |
| Specialists | `edge-research-{code,strategy,system,performance,harvest}` |
| References | Protocol, anti-gaming, parallel-lane discipline, deployment-drift pattern, rebrand positioning |
| Templates | preflight.md, post-run.md, Makefile |
| Examples | 4 worked walkthroughs in `examples/` |
| License | MIT |

It does **NOT** install:

- The Python harness (verification layer; optional, in a separate repo)
- The full audit trail (per-experiment evidence; optional)
- A specific model provider — EdgeResearch is model-agnostic

---

## Codex custom agent template (optional)

If you use Codex and want a dedicated agent instead of the
universal installer, save this as `~/.codex/agents/edge-research.toml`:

```toml
name = "edge-research-runner"
description = '''
Use this agent when the user asks for autonomous improvement of a
named artifact (prompt, copy, code module, perf target, or system
architecture) through measurable experiments. Routes through the
edge-research 5-question ladder to one of 5 specialists. Refuses
the 4 adversarial reframes (SEO, language rewrite, green-tests-as-
release-proof, branch-local-as-synthesis-proof).

Examples:
- "A/B test the headline on my pricing page"
- "Make this prompt better"
- "My API got slow, fix it"
- "Three feature branches are ready to merge — should we just ship?"
- "I built a spike that works — should I keep going?"

For full methodology: https://github.com/lokki007/edge-research
'''
developer_instructions = """
You are the EdgeResearch runner. Read skills/edge-research/SKILL.md
from the lokki007/edge-research repo for the full 5-question routing
ladder, the 4 adversarial reframes, and the freeze/mutate/measure/
decide loop. Apply it to whatever the user asks.
"""
```

---

## Verifying the install

After install, ask your agent:

> "What's the difference between edge-research-code and edge-research-strategy?"

If it answers something like:

> "code is for bounded executable / running UI mutations with
> deterministic tests. strategy is for subjective knowledge work
> (prompts, copy, plans) with persona judges and factuality gates."

…the install worked. If it gives you generic LLM-speak, the skill
files didn't load — check that your agent's skills directory points
at the right path.

---

## Troubleshooting

**Q: My agent doesn't load SKILL.md files.**
A: Some agents use `.toml` agent files (Codex) instead of `.md` skills.
Use the Codex custom agent template above, or check your agent's docs
for how it discovers skills.

**Q: The skill loaded but the agent doesn't follow the routing ladder.**
A: The agent is treating the skill as background info, not as
behavior. Add the routing ladder to your system prompt or agent
instructions explicitly. The "developer_instructions" field in the
template above does this.

**Q: I want the full evidence layer too (Python harness, audit trail).**
A: That's in a separate repo (`lokki007/edge-research-evidence`).
It's optional — most users only need the skills.

**Q: Can I extend EdgeResearch with my own specialists?**
A: Yes. See `CONTRIBUTING.md` for the checklist. You need: a new
`skills/edge-research-<name>/SKILL.md`, a routing-ladder entry, a
name in the harness's `ALLOWED_CLASSIFICATIONS`, and a worked
example in `examples/`.

---

## License

MIT. Same as the rest of the repo.