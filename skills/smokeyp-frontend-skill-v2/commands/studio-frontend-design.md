---
description: Create a studio-grade frontend design direction with tokens, HTML scaffold, and self-critique.
argument-hint: "[product/page/app description]"
---

# Studio Frontend Design

Run the `studio-frontend-design` skill end-to-end for the supplied product,
page, app, or screen. If arguments were supplied after the command, treat
them as the design brief; otherwise ask one concise question for the
product context.

The output must include:

1. **Brief** — product reality, art direction (named), UX spine, visual
   system, production contract, anti-slop defense.
2. **Artifacts** — a filled-in `tokens.css`, `type.css`, `motion.css`, and
   one runnable HTML scaffold derived from
   `skills/studio-frontend-design/assets/scaffolds/`. Save to `output/`.
3. **Self-critique** — re-read `references/studio-quality-gates.md` and
   revise until no fail conditions remain. Emit a one-line "what changed"
   note per revision.
4. **Visual verification** (when possible) — run
   `scripts/render_preview.py output/<page>.html` to screenshot at 320,
   768, 1024, 1440.

Do not stop at aesthetic adjectives. Do not stop at a markdown spec. The
deliverable is direction + tokens + runnable scaffold + screenshots.

If the user wants full component code or an app, hand off to the
`frontend-design` skill with the brief and `tokens.css` as input.

Codex invocation alias: `$studio-frontend-design`.
