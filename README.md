# modweck-bundle

A curated starter pack of Claude Code rules, agents, skills, and safety-net hooks.
Installs into `~/.claude/` and works automatically in the Claude Code CLI
and the official Claude Code extensions for VS Code and JetBrains.

**Note:** This bundle does NOT work with Cursor, Continue.dev, or other
AI-IDEs that aren't built on Claude Code — they use different config
systems and don't read `~/.claude/`.

**Designed for self-taught devs who want guardrails without ceremony.**
You don't need to read this whole file to use it. Just install and code.

---

## Install (one command)

```bash
cd modweck-bundle
./install.sh
```

That's it. The script:

- Drops a few files into `~/.claude/`
- **Never overwrites anything you already have** (if a file exists, it skips it)
- Stages the hooks file for you to merge in manually (one copy-paste)

Want to see what it'll do without actually doing it?

```bash
./install.sh --dry-run
```

---

## Optional: install runtime dependencies (Mac)

The bundle works out-of-the-box for most things, but a few pieces need
external tools to be fully functional. None of this is mandatory — the
bundle gracefully degrades if a tool is missing. Skip this section if you
just want to try Claude with the new skills/rules/agents.

### What you get by installing this

| Tool | Unlocks |
|---|---|
| **node + pnpm** | Auto-format (Prettier), auto-lint (ESLint), and end-of-session type-check (tsc) hooks. Without these, the hooks do nothing. |
| **python3 + playwright** | The `smokeyp-frontend-skill-v2` skill's auto-screenshot step (renders the design at 320 / 768 / 1024 / 1440 px). Skill still produces tokens + HTML + critique without it. |

### One-shot install script (Mac, with Homebrew)

Copy-paste this whole block into your terminal. It's safe to re-run — it
won't break anything if some tools are already installed.

```bash
# 1. Make sure Homebrew is installed (skip if you already have brew)
if ! command -v brew >/dev/null 2>&1; then
  /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
fi

# 2. Install Node.js, Python 3, and pnpm (idempotent — safe to re-run)
brew install node python@3 pnpm

# 3. Install Playwright (Python package) + the Chromium browser it drives
pip3 install --upgrade playwright
playwright install chromium

# 4. Verify everything landed
echo
echo "=== Verification ==="
for tool in node pnpm python3; do
  if command -v $tool >/dev/null 2>&1; then
    echo "  OK  $tool  ($(command -v $tool))"
  else
    echo "  MISSING  $tool"
  fi
done
python3 -c "import playwright; print('  OK  playwright (Python package)')" 2>/dev/null \
  || echo "  MISSING  playwright (Python package)"
echo
echo "If all rows say OK, you're set."
```

### What happens if you skip this

Nothing breaks. The bundle still works. You just don't get:
- Auto-formatted code on save (Prettier hook silently no-ops)
- Auto-linted code on save (ESLint hook silently no-ops)
- End-of-session type checking (tsc hook silently no-ops)
- Auto-screenshots from the frontend design skill (you still get tokens + HTML)

You can install the dependencies later, any time. Nothing in the bundle
needs to be reinstalled or reconfigured when you do.

---

## What you got, and what each piece does for you

There are four tiers. You don't have to know which is which — they all
just work. This section is so you understand the value you're getting.

### Tier 1 — Engineering standards (rules)

Rules are markdown files that get loaded into **every Claude session
automatically**, on every project. They're not invoked — they're always
on. Think of them as Claude's permanent operating instructions for how
you want it to write code.

| Rule | What it does for you |
|---|---|
| **`coding-style.md`** | The universal principles: prefer immutability, keep functions small, validate input at boundaries, name things clearly, handle errors explicitly. Sets the baseline for every line of code Claude writes. |
| **`security.md`** | The security checklist Claude runs through before any commit — no hardcoded secrets, validated input, parameterized queries, no leaky error messages. Critical guardrail for self-taught devs. |
| **`git-workflow.md`** | Commit message format (`feat:`, `fix:`, `refactor:`, etc.) and PR conventions. Also: never force-push to main, never commit `.env`, never amend pushed commits. |
| **`setup-aware-execution.md`** | The single most useful rule for avoiding "weird errors that take hours to debug." Forces Claude to detect your package manager from the lockfile (so it never mixes `npm` into a `pnpm` repo), verify tools exist before using them, and stop after 2 failed attempts at the same kind of fix instead of spiraling. |

Unlike everything else in this bundle, rules **cannot be forgotten** —
Claude can't choose to ignore them. They load into the system prompt
before every session.

### Tier 2 — The "invisible safety net" (hooks)

These run **automatically** every time Claude writes or edits a file.
You don't ask for them, you don't invoke them, they just happen.

| Hook | What it does for you |
|---|---|
| **Format on edit** | Every file Claude saves comes out properly formatted (via Prettier). No more "why does this code look weird." |
| **Lint on edit** | Catches obvious bugs and style issues as files are written. ESLint fixes what it can automatically. |
| **Type check on Stop** | At the end of every Claude session, runs `tsc --noEmit`. If something's broken type-wise, you'll know before you ship. |

**Activation step** (one-time):

The installer stages these hooks at `~/.claude/modweck-hooks.json` but does
NOT touch your `~/.claude/settings.json`. To activate:

- **If you don't have a `settings.json` yet:**
  ```bash
  cp ~/.claude/modweck-hooks.json ~/.claude/settings.json
  ```

- **If you already have a `settings.json`:**
  Open both files in your editor, and copy the `"hooks"` block from
  `modweck-hooks.json` into your existing `settings.json`. If that sounds
  intimidating, ask Claude itself to do the merge — it'll handle it.

The hooks all "soft-fail": if `pnpm` or `prettier` isn't installed in a
given project, the hook quietly does nothing instead of breaking. You don't
need to have these tools installed everywhere — they just enhance the
projects that use them.

### Tier 3 — Skills that compensate for missing knowledge

Skills auto-fire when their description matches what you're doing. You
don't invoke them by name — Claude picks them up when relevant.

| Skill | What it does for you |
|---|---|
| **`verification-before-completion`** | The single most valuable skill in this bundle. Forces Claude to actually verify with real commands that work is done before claiming "all set." Kills the "I think it works" lie. |
| **`systematic-debugging`** | When something breaks, this guides Claude through a real debugging process instead of guessing. Has companion docs on root-cause tracing, defense-in-depth, and isolating flaky tests. |
| **`brainstorming`** | Before building any new feature, this skill makes Claude clarify what you actually want — your requirements, constraints, and design — before writing code. Saves entire rebuilds. |
| **`smokeyp-frontend-skill-v2`** ⚡ | Studio-grade frontend design workflow. Produces named art direction, OKLCH color tokens, fluid typography, motion vocabulary, runnable HTML scaffolds, screenshots at 4 breakpoints, and a self-critique against quality gates. **Use when you want UI that doesn't look like generic AI output.** Explicit invocation only — say "use smokeyp-frontend-skill-v2" or describe wanting "studio-grade" design. |

> ⚡ **About `smokeyp-frontend-skill-v2`:** This is Pete's personal frontend
> design skill. It's bundled here because it's the antidote to the "looks
> like every other Tailwind template" problem most AI-generated UIs have.
> Trigger words: "studio-grade frontend design", "named art direction",
> "use smokeyp-frontend-skill-v2". The skill has helper Python scripts
> for screenshot rendering — if you want those to work, you need Python 3
> and Playwright installed (`pip install playwright && playwright install`).
> Without Python/Playwright, the skill still works for the design direction
> and HTML output, just no auto-screenshots.

**Plus these commands** (you invoke them manually by typing `/`):

| Command | What it does for you |
|---|---|
| **`/whats-available`** | Type this followed by what you're trying to do (e.g., `/whats-available build a landing page`) and Claude will scan everything installed — skills, commands, agents, hooks — and tell you which ones fit your task. Solves "I know I installed something useful but I forget what it's called." |
| **`/revise-claude-md`** | After a productive session, run this to capture what was learned into your project's `CLAUDE.md`. Makes every future session smarter. |

### Tier 4 — Review agents (second pair of eyes)

Agents are like specialized reviewers Claude can hand off to. You don't
have to invoke them manually — Claude will use them when appropriate. But
you can also just type something like "have the security-reviewer look at
this" if you want to force it.

| Agent | What it does for you |
|---|---|
| **`code-reviewer`** | General quality review after writing or modifying code. Catches bugs, anti-patterns, missing tests, and bad naming. |
| **`security-reviewer`** | **The most important one in this tier.** Reviews any code that handles user input, authentication, API endpoints, or sensitive data. Flags hardcoded secrets, SQL injection, XSS, and OWASP Top 10 stuff. Self-taught devs ship security holes constantly — this is your guardrail. |
| **`typescript-reviewer`** | Catches TypeScript-specific issues — type safety problems, async/await mistakes, and idiomatic patterns. Use if you're working in TS/JS. |
| **`build-error-resolver`** | When a build fails, this agent diagnoses and patches with minimal changes. Don't panic when red text appears — Claude can use this. |

---

## Already built into Claude Code (no install needed)

A couple of skills I recommended but didn't bundle, because Claude Code
already includes them out of the box:

- **`/init`** — type this in any project to bootstrap a `CLAUDE.md` file.
  Claude scans the codebase and writes documentation of how your project
  works. Every project should have one.
- **`/simplify`** — reviews recently changed code and suggests
  simplifications without breaking behavior. Catches overengineering.

You'll see them in your slash-command list automatically.

---

## How to use it day-to-day

You mostly don't have to do anything different. Just code with Claude
like normal. But here are the moments where this bundle helps:

| When this happens | The bundle does this |
|---|---|
| Claude saves a file | Format + lint fire automatically |
| Claude says "all done!" | The verification skill should make it actually verify with commands |
| You're about to build something new | The brainstorming skill should kick in and ask clarifying questions |
| Something's broken and you don't know why | Mention "debugging" or "investigate" and the systematic-debugging skill fires |
| You touch auth, API, or user input | The security-reviewer agent should be invoked — if not, you can type "have security-reviewer check this" |
| You finish a productive session | Run `/revise-claude-md` to capture learnings |
| You start a new project | Run `/init` to bootstrap docs |

---

## What's *not* in this bundle (and why)

I deliberately left these out to avoid overwhelming you:

- **Test-driven development skill** — controversial pick, but most
  self-taught devs find strict TDD too rigid early on. Grow into it.
- **Plugin-development tools** — you don't need to build plugins yet.
- **Code modernization tools** — for legacy COBOL/Java migrations, not
  your world.
- **The 200+ design-research / design-systems skills** — overwhelming
  without a use case. Pete will hand you `frontend-design` and
  `whats-available` separately if you want UI help.

You can always add more later. Run `/whats-available` (included in this
bundle) to see what else is installed on your system.

---

## Where stuff lives after install

```
~/.claude/
├── rules/
│   └── common/
│       ├── coding-style.md            ← Tier 1 (always loaded)
│       ├── security.md                ← Tier 1
│       ├── git-workflow.md            ← Tier 1
│       └── setup-aware-execution.md   ← Tier 1
├── agents/
│   ├── build-error-resolver.md        ← Tier 4
│   ├── code-reviewer.md               ← Tier 4
│   ├── security-reviewer.md           ← Tier 4
│   └── typescript-reviewer.md         ← Tier 4
├── skills/
│   ├── brainstorming/                 ← Tier 3
│   ├── systematic-debugging/          ← Tier 3
│   ├── verification-before-completion/ ← Tier 3
│   └── smokeyp-frontend-skill-v2/     ← Tier 3 (design)
├── commands/
│   ├── revise-claude-md.md            ← Tier 3 command
│   └── whats-available.md             ← Tier 3 command (discovery)
├── modweck-hooks.json                 ← Tier 2 (needs to be merged into settings.json)
└── settings.json                      ← Where hooks go (you merge them in)
```

---

## Troubleshooting

**"The hooks aren't firing"**
→ You probably haven't merged `modweck-hooks.json` into `settings.json`
yet. Re-read the "Activation step" above.

**"A hook is causing errors"**
→ All hooks soft-fail — they shouldn't break anything even if the tools
aren't installed. If one is genuinely misbehaving, open
`~/.claude/settings.json`, find the `"hooks"` block, and delete the
offending entry. Restart Claude Code.

**"The skills aren't auto-firing"**
→ Restart Claude Code after install. Skills and rules are loaded at session start.

**"How do I know the rules are actually loaded?"**
→ Open a new Claude session and ask: "What engineering standards do you
see in my user-level instructions?" Claude should list the rules from
`~/.claude/rules/common/`. If it doesn't, you may be using Cursor or
another non-Claude-Code IDE — see the note at the top of this README.

**"I want to update / reinstall"**
→ Just re-run `./install.sh`. It'll skip anything that already exists.
To force-reinstall a piece, delete it from `~/.claude/` first, then
re-run the script.

---

## Credit

Curated by Pete for Modweck. Skills are from the
[claude-plugins-official superpowers plugin](https://github.com/anthropic-experimental/claude-code-plugins).
Agents are from Pete's personal collection.

If you find yourself wanting more, the full superpowers plugin has 15+
additional skills (TDD, planning, code review workflows, parallel agents)
that you can grow into.
