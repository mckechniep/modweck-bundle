# Production UI Contract

Use this reference when turning a design direction into implementation-ready
frontend guidance.

## State Matrix

Every interactive component needs states:

- default
- hover
- focus-visible
- active/pressed
- disabled
- selected/current
- loading
- empty
- error
- success
- permission denied
- offline or delayed data, when relevant
- reduced motion

State changes must be visible without relying on color alone.

## Accessibility

Specify:

- keyboard path for primary workflows
- focus order and focus style
- semantic headings and landmarks
- label text for icon-only controls
- contrast requirements in real components
- error messaging tied to the relevant field or action
- touch target sizing
- reduced-motion fallback

Do not trade readability for visual novelty.

## Responsive Behavior

Define behavior for:

- small mobile
- large mobile
- tablet
- desktop
- wide desktop

Use stable dimensions and responsive constraints for fixed-format UI like
boards, grids, toolbars, counters, tiles, and canvases. Text must not overlap or
overflow its container. Avoid viewport-scaled font sizes.

## Implementation Handoff

Name the concrete pieces:

- design tokens: colors, typography, spacing, radii, shadows, borders, motion
- component inventory
- data requirements
- image and asset requirements
- responsive rules
- accessibility rules
- interaction states
- loading and error behavior
- QA checks

For React/Next work, identify which components should be server-rendered, which
need client interaction, and where state should live.

## Visual QA

Before calling a UI done, verify:

- desktop and mobile screenshots
- no text overlap
- no off-screen controls
- readable contrast
- keyboard focus works
- loading and error states render
- generated or searched assets load
- canvas or 3D content is nonblank when used
- no generic placeholder copy remains

If a dev server is required, run it and inspect the real rendered page before
claiming the interface is complete.
