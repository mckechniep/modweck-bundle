# Motion Vocabulary

Motion is a state-change channel. It tells the user what happened, where they
are, what's interactive, and what can be undone. Decorative motion that
conveys none of those is noise.

Pair this reference with `assets/scaffolds/motion.css`, which ships the
tokens and presets described below.

## The Three Rules

1. **Compositor-friendly only.** Animate `transform`, `opacity`, `filter`,
   `clip-path`. Never `width`, `height`, `top`, `left`, `margin`, `padding`,
   `border-width`, `font-size`. Layout-bound animations stutter on mid-range
   hardware and burn battery.

2. **Pair every animation with a reduced-motion fallback.** The fallback
   should still convey state — usually opacity. Users who set
   `prefers-reduced-motion: reduce` are not asking you to disable feedback;
   they're asking you to disable kinetics.

3. **Match duration to distance and significance.** Small movements over
   short distances should resolve quickly. Hierarchy of duration matters as
   much as hierarchy of size.

## Duration Scale

| Token | Value | Use for |
|---|---|---|
| `--dur-instant` | 0ms | feedback that must feel synchronous (button press visual) |
| `--dur-micro` | 120ms | hover, color shifts, micro-affordances |
| `--dur-fast` | 180ms | small element enter/exit, tooltips, status pills |
| `--dur-normal` | 240ms | panel enter, card reveal, sheet open |
| `--dur-slow` | 380ms | page-level transition, route change |
| `--dur-deliberate` | 600ms | loading reveal, choreographed sequence (rare) |

Anything over 600ms is theater. Use it only when the motion *is* the
content (a data narrative, a celebration moment, a deliberate pause).

## Easing Vocabulary

| Token | Curve | Use for |
|---|---|---|
| `--ease-standard` | `cubic-bezier(0.2, 0, 0, 1)` | most UI motion, default |
| `--ease-emphasis` | `cubic-bezier(0.3, 0, 0, 1)` | element entering screen with prominence |
| `--ease-exit` | `cubic-bezier(0.4, 0, 1, 1)` | element leaving screen |
| `--ease-spring` | `cubic-bezier(0.34, 1.56, 0.64, 1)` | playful overshoot, sparingly |
| `--ease-linear` | `linear` | progress bars, marquees only |

Avoid `ease-in-out` as a default; it makes motion feel sluggish in both
directions. Real-world motion accelerates differently from how it decelerates.

## State Channels — When Motion Earns Its Place

- **Arrival:** new content appears → `--dur-normal` rise + fade with `emphasis`
- **Dismissal:** content leaves → `--dur-fast` fade with `exit`
- **Hover:** affordance preview → `--dur-micro` color/transform
- **Press:** confirms input registered → instant scale(0.97)
- **Loading reveal:** masked content unveils → `--dur-deliberate` clip-path
- **Focus:** never animate the focus ring away; users must see it
- **Page transition:** route change → `--dur-slow` shared-element morph if
  possible, otherwise crossfade
- **Error:** brief shake or color flash (always paired with text)
- **Success:** check-mark draw-on (clip-path) for confirmation moments

## Patterns to Avoid

- **Bounce on every interaction.** Spring easing should be a moment, not
  the default. A bouncing button on every click is a distraction.
- **Long scroll-triggered reveals.** If every section fades up on scroll,
  the page feels slow and the motion conveys nothing.
- **Animating layout properties.** `width` transitions cause reflows; use
  `transform: scaleX()` and reserve the layout space.
- **Parallax that hijacks scroll speed.** Native scroll feel is sacred.
  Layered parallax is fine; speed-modified parallax breaks expectations.
- **Loading spinners on fast operations.** Anything under 300ms should not
  show a spinner; flash of spinner is worse than nothing. Use skeleton or
  delayed-reveal pattern instead.

## Reduced-Motion Contract

The scaffolded `motion.css` collapses durations to 1ms and removes translate
transforms inside a `prefers-reduced-motion: reduce` media query. Custom
animations beyond the scaffold must follow the same pattern:

```css
@media (prefers-reduced-motion: reduce) {
  .my-custom-anim {
    animation: my-fade var(--dur-fast) var(--ease-standard) both;
  }
}
@keyframes my-fade { from { opacity: 0 } to { opacity: 1 } }
```

The key principle: the user still gets feedback that something changed.
They just don't get the kinetic delivery.

## When You're Stuck

Ask: "If I removed this animation, would the user be unsure what just
happened?" If no, the animation is decoration and should be cut. If yes,
the animation has a job — keep it but make it earn its duration.
