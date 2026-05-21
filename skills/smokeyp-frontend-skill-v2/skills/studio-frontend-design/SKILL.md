---
name: studio-frontend-design
description: "Produces studio-grade frontend design directions and runnable artifacts — named art direction, OKLCH tokens, fluid type, motion vocabulary, HTML scaffolds, breakpoint screenshots, state matrix, a11y + responsive contract, and a self-critique against studio quality gates. Use this skill ONLY when the user explicitly invokes it by name — for example 'use the studio-frontend-design skill', 'run studio-frontend-design', 'start smokeyp-frontend-skill-v2', or explicitly asks to produce frontend design work under the SmokeyP studio workflow. Do NOT trigger on general UI questions, casual styling, marketing design, print deliverables, or any task that does not explicitly name this skill. Explicit invocation only."
---

# Studio Frontend Design

Create frontend work that feels authored, specific, and buildable. The target
is not "modern" or "clean"; the target is a named, product-specific design
system that ships — with tokens, components, states, responsive behavior, and
accessibility decisions all decided together, not in separate phases.

This skill produces two things every time:

1. **A brief** describing the direction, system, and contract.
2. **An artifact** — at minimum a filled-in `tokens.css` and one runnable
   HTML scaffold derived from `assets/scaffolds/`. When the user wants real
   implementation (React components, full app), hand off to the
   `frontend-design` skill with the brief and tokens as input.

## Default Workflow

1. **Establish product reality.** Audience, task, business goal, page/app
   type, brand constraints, real content shape, data density, production
   stack, deployment.
2. **Define the UX spine before styling.** Primary goal, scan order,
   navigation, conversion or task path, and the required state set.
3. **Commit to one nameable art direction.** It must shape typography,
   layout, color, components, media, motion, and interaction — not just
   the background. If you cannot name it in one specific phrase, you don't
   have a direction yet. See `references/style-directions.md` for starters
   and `references/worked-example-field-dispatch.md` for one worked end-to-end.
4. **Build the visual system** on top of the scaffolds. Override the family
   slots in `type.css`, the OKLCH values in `tokens.css`, and the motion
   durations/easings in `motion.css` as the direction requires. The role
   structure stays; the values change.
5. **Make it production-ready.** Responsive rules, accessibility decisions,
   complete state matrix, content-length handling, performance constraints,
   and the first three components to build. See
   `references/production-ui-contract.md`.
6. **Emit the artifacts.** Always include the filled-in `tokens.css` and a
   runnable HTML scaffold derived from `assets/scaffolds/base.html`. The
   scaffold must show: a hero shaped to the direction, a palette swatch
   strip, a type specimen, and a state-matrix demo for the primary button.
   Save under `output/` next to the working directory unless the user
   specifies otherwise.
7. **Self-critique.** Re-read `references/studio-quality-gates.md`. For
   every failing condition in your own output, revise. Emit a one-line
   "what changed" note per revision. Stop when no fail conditions remain.
8. **Verify visually.** If a render environment is available, run
   `scripts/render_preview.py <html>` to screenshot the scaffold at 320,
   768, 1024, and 1440. Inspect the screenshots for text overlap, focus
   visibility, contrast, and broken layout. Do not claim "production-ready"
   without this step when feasible.

If the request is underspecified, ask at most one high-impact question. If
the user wants momentum, infer reasonable defaults and state them briefly.

## What To Add For Studio-Grade Output

Always include these unless the user explicitly asks for a lighter brief:

- A one-phrase art direction that would feel wrong for a direct competitor.
- A first-viewport composition strategy, not just a hero headline.
- A real hierarchy map: primary, secondary, tertiary, muted/background.
- A type system with display, body, UI label, numeric, and code/data roles.
- A color system with semantic roles, state variants, and contrast notes.
- A component state matrix: hover, focus-visible, active, disabled,
  loading, selected, empty, error, success, permission-denied,
  reduced-motion.
- Asset direction: real product/place/person/state imagery, custom graphic
  language, or purposeful generated assets. Never atmospheric filler.
- Responsive behavior across small mobile, large mobile, tablet, desktop,
  wide desktop.
- Accessibility and keyboard expectations tied to the actual workflow.
- Implementation notes: tokens, components, CSS/layout constraints, and
  QA checks.
- **The filled-in `tokens.css` and one runnable HTML scaffold.**

## Reference Loading

Load only the reference that matches the task. Each is small on purpose.

- **`references/studio-quality-gates.md`** — pass/fail criteria, fail
  conditions, review language. Always read before Step 7 (self-critique).
- **`references/art-direction-systems.md`** — typography, color, layout,
  motif, image, motion systems at the abstract level.
- **`references/style-directions.md`** — concrete starter sketches for
  editorial, neo-brutalism, glassmorphism, dark luxury, bento, and
  scrollytelling. Use during Step 3 (commit to a direction).
- **`references/worked-example-field-dispatch.md`** — one full art
  direction worked end-to-end. Use as the *shape* every brief should take.
- **`references/motion-vocabulary.md`** — duration scale, easing names,
  reduced-motion contract, patterns to avoid. Pair with
  `assets/scaffolds/motion.css`.
- **`references/production-ui-contract.md`** — state matrix, a11y,
  responsive, handoff, visual QA.
- **`references/product-patterns.md`** — landing pages, dashboards, SaaS
  apps, local service sites, commerce, portfolios.

## Scripts

- **`scripts/audit_frontend_brief.py <path>`** — audit an existing brief,
  generated design, CSS, JSX, HTML, or markdown for slop language,
  missing concepts, default-Tailwind palette density, centered-alignment
  overuse, uniform card-grids, Lucide-only icons, placeholder copy, and
  hex-color sprawl. Exit code reflects severity; use `--fail-threshold`
  to tune.
- **`scripts/render_preview.py <html>`** — screenshot the produced
  scaffold at four breakpoints using Playwright. Required for any claim
  that the design is verified.

## Handoff To Implementation

When the user wants real code (React components, full pages, an app):

1. Finish this skill's brief + scaffolds first. Do not skip to code.
2. Pass the brief, the filled-in `tokens.css`, and `references/worked-example-field-dispatch.md` (as a shape reference) to the `frontend-design` skill.
3. The implementer should keep the token role names, the state matrix, the
   responsive contract, and the motion vocabulary verbatim. Values can
   change; the structure cannot.

This skill owns the *direction*. `frontend-design` owns the *codebase*.
Confusing the two produces either pretty briefs that never ship or polished
code that has no idea why it looks the way it does.

## Output Shape

Return this structure for design generation:

```markdown
# Frontend Design Direction — <one-phrase name>

## Product Reality
- Primary user:
- Primary task:
- Business goal:
- Page/app type:
- Production stack:
- Assumptions:

## Art Direction
- Name: <one specific phrase>
- Visual personality:
- This must not feel like:
- Product-specific motif:

## UX Spine
- Primary path:
- Scan order:
- Required sections/views:
- Trust/proof/comprehension needs:

## Visual System

### Typography
| Role | Family | Notes |
| --- | --- | --- |
| Display | | |
| Body | | |
| UI label | | |
| Numeric | | |
| Code | | |

### Color (semantic roles in OKLCH)
| Role | Value | Notes |
| --- | --- | --- |
| canvas | | |
| surface | | |
| action | | |
| success | | |
| warning | | |
| error | | |
| focus | | |

Include a swatch row in the scaffold:
`<div style="background: oklch(...);">action</div>` × all roles.

### Layout rhythm
### Components (first three to build)
### Media / assets
### Motion (use durations/easings from motion.css)

## Production Contract
- Responsive behavior (320 / 768 / 1024 / 1440 / wide):
- State matrix (per primary interactive component):
- Accessibility (keyboard path, focus order, contrast, target sizing):
- Performance / asset constraints:
- Components to build first:

## Anti-Slop Defense
- Why this is not a generic template:
- What would make it fail:
- Quality-gates self-critique (Step 7 results):

## Artifacts Emitted
- `output/tokens.css` — derived from `assets/scaffolds/tokens.css`
- `output/type.css` — derived from `assets/scaffolds/type.css`
- `output/motion.css` — derived from `assets/scaffolds/motion.css`
- `output/<page-name>.html` — derived from `assets/scaffolds/base.html`
- Screenshots (if rendered): `output/screens/*.png`
```

For audits, lead with findings ordered by severity, with concrete fixes
("the smallest fix that changes the result is..."). Use the review language
in `references/studio-quality-gates.md`.
