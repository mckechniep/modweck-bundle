---
description: Find relevant skills, commands, plugins, and agents for what you're trying to do.
argument-hint: "[what you're trying to do, e.g., 'build a landing page' or 'set up a color system']"
---
# /whats-available

Help the user find the right tools for their task from what's installed in their Claude Code environment.

## Behavior

### Step 1: Understand the Goal

If `$ARGUMENTS` is provided, use it as the user's goal. Otherwise, ask:

> **What are you trying to accomplish?**
> Describe the task, feature, or problem — doesn't need to be precise.

### Step 2: Scan Installed Capabilities

Review ALL of the following sources to find what's relevant to the user's goal. Read descriptions and "when to use" fields to judge relevance.

**Commands** (user-invokable via `/command-name`):
- Global: `~/.claude/commands/*.md`
- Plugin commands: listed in the skill list provided by the system

**Skills** (invokable via Skill tool, sometimes auto-triggered by Claude):
- Listed in the system's available skills section
- Each has a description and trigger conditions

**Agents** (subagents Claude can spawn via the Agent tool):
- Custom agents: `~/.claude/agents/*.md` — read each file's description and "when to use"
- Built-in agents listed in Claude's Agent tool definition (code-reviewer, planner, etc.)

**Plugins** (bundles containing skills + commands + agents + hooks):
- Installed plugins visible from the skill/command namespaces (e.g., `ui-design:*`, `superpowers:*`)

**Rules** (always-active instruction files):
- `~/.claude/rules/` — these aren't invokable but shape behavior automatically

**Hooks** (deterministic automation):
- Defined in `~/.claude/settings.json` under `hooks` — run automatically at lifecycle events

### Step 3: Present Results

Organize findings into three sections:

#### A. Directly Relevant

Things that specifically address the user's stated goal. For each item, show:

```
/command-name or skill-name
  What it does: [one line]
  How to use it: [invocation method]
  Activation: [see activation categories below]
```

#### B. Supporting / Adjacent

Things that could help with part of the task or a follow-up step. Same format but briefer.

#### C. Background (Active Automatically)

Rules, hooks, and auto-triggered skills that will influence the work without the user doing anything. For each:

```
rule or hook name
  What it does: [one line]
  How it activates: [always loaded / fires on event X / Claude uses proactively]
```

### Activation Categories

Label every item with exactly one of these:

| Label | Meaning |
|-------|---------|
| **You run it** | User must explicitly type a `/command` or ask Claude to use it |
| **Claude may use it** | Claude decides based on context — not guaranteed, depends on judgment |
| **Claude should use it** | Claude's rules/instructions say to use this proactively — likely but not enforced |
| **Always active** | Rules loaded into context, hooks wired to events — runs without anyone deciding |

### Step 4: Suggest a Starting Point

End with a clear recommendation:

> **Where to start:** [specific command or action] — [why this is the right entry point]
>
> **Suggested flow:** [if multiple things chain together, show the order]

## Formatting Rules

- Keep descriptions to one line each — this is a menu, not documentation
- Group by relevance, not by type (don't list all skills then all commands — interleave by relevance)
- If nothing is relevant, say so honestly — don't stretch to include marginal matches
- Cap output at ~20 items across all sections — filter aggressively for relevance
- Bold the top 3 most relevant items
