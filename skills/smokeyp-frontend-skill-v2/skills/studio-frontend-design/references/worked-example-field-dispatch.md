# Worked Example — Field-Service Dispatch Console

A complete art direction worked from name through implementation. Use this as
the shape every full brief should take. Replace the specifics with the actual
product reality; keep the depth.

## Product Reality

- Primary user: dispatcher at an HVAC / plumbing / electrical company managing 8–40 technicians
- Primary task: assign incoming jobs to the right tech, reroute on emergencies, track SLA risk
- Business goal: reduce mean time-to-dispatch, hit response-window SLAs, keep technicians billable
- Page/app type: persistent operational dashboard, primary screen all day
- Production stack: React + Vite + CSS modules, deployed behind SSO
- Assumptions: keyboard-driven power users, ambient noise/distraction, two monitors common

## Art Direction

**Name:** "municipal archive meets field-service dispatch."

Civic-signage typography (heavy slab numerals, all-caps map labels) crossed
with operational color cues borrowed from utility-truck dashboards. Surfaces
read like a port-authority departures board — calm, mass-density, with
deliberate moments of state color.

**This must not feel like:** generic SaaS purple, glassy floating cards,
analytics-startup pastel charts, anything Notion-shaped.

**Product-specific motif:** a route-number badge system. Every job, technician,
and shift carries a fixed-width alphanumeric code in the slab numeric face
(`R-2049`, `T-08`, `S-2025-W22`). The badge is the unit of reading.

## UX Spine

- **Primary path:** new job arrives → dispatcher scans risk → assigns to tech → confirms ETA
- **Scan order:** map / status board → SLA-at-risk queue → tech roster → recent activity
- **Required views:** Live board (default), Job detail, Technician detail, Schedule day-grid, Reports
- **Trust / comprehension:** every status change shows who/when; undo is one keystroke; offline state never silently drops writes

## Visual System

### Typography

- Display: **Manifold CF** (geometric slab) — for badges, totals, headers
- Body: **Inter** — readability on dense panels
- UI label: **Inter Display, 600 weight, 0.08em tracking, uppercase**
- Numeric: **Manifold CF tabular, slashed zero** — for metrics, codes, times
- Code/data: **JetBrains Mono** — for IDs in logs only

Type rules:
- Badges (`R-2049`) always tabular and uppercase. Never wrap.
- Status verbs always small caps (`DISPATCHED`, `ON ROUTE`, `ARRIVED`).
- No font size below 13px in the live board; dispatcher reads from 28+ inches.

### Color

Roles (light theme; dark mirrors with same hue):
- `--color-canvas`: oklch(96% 0.01 70) — warm paper, not cool slate
- `--color-surface`: oklch(100% 0 0)
- `--color-surface-raised`: oklch(98% 0.012 70)
- `--color-border-strong`: oklch(60% 0.02 70) — strong enough to define table cells
- `--color-text`: oklch(20% 0.015 60)
- `--color-action`: oklch(46% 0.13 32) — fire-truck red, used sparingly
- `--color-success`: oklch(58% 0.16 145) — "on route" green
- `--color-warning`: oklch(72% 0.18 80) — "SLA at risk"
- `--color-error`: oklch(54% 0.22 28) — "breach"
- `--color-route-badge-bg`: oklch(94% 0.01 70) — neutral paper field for codes

Rule: red is reserved for the live "needs dispatch" queue and emergency
overrides. If red appears anywhere else, the design has lost the thread.

### Layout rhythm

- **Three-column live board** (Queue • Map+Roster • Activity), no responsive
  collapse on desktop — this is a desktop-first app.
- Cards are **not uniform**: queue cards are tall and information-dense,
  roster rows are short and scannable, the map is a single large surface.
- Dense panels, calm overall — generous outer margins, tight inner padding.
- Sticky toolbar with shift/date/region selectors.

### Components (first to build)

1. `RouteBadge` — fixed-width alphanumeric, three variants (job, tech, shift)
2. `StatusPill` — small-caps verb + dot, eight states
3. `QueueCard` — job summary, SLA timer, priority, assign button
4. `TechRosterRow` — name, code, current job, ETA, availability indicator
5. `LiveBoard` — three-column layout, sticky toolbar, keyboard shortcuts
6. `JobDetailDrawer` — opens from queue, full history timeline
7. `MapPanel` — Mapbox-backed, custom marker style matching the badge motif

### Imagery / motifs

- The route-badge motif is the entire identity. No stock illustration.
- Map tiles: custom Mapbox style — desaturated paper base, route lines in
  action-red, technician dots in success-green.
- Empty states: hand-set ASCII-shaped illustrations from the badge type face.

### Motion

- New job arrival: badge rises in (`a-rise`, 240ms, emphasis ease) with a one-frame
  red flash on the SLA timer to draw the eye.
- Assign action: queue card scales down 4% and translates into the roster row.
- Status changes: pill color crossfades over 180ms; no jiggle.
- Reduced-motion: arrival uses opacity fade only, no translate.
- Sounds: optional toggle for new-job chime; OFF by default.

## Production Contract

- **Responsive:** desktop-first. Below 1100px, app shows "Live board not
  supported on this width — open Job Queue instead" with a link to a
  mobile-shaped Queue view. Don't pretend the live board collapses gracefully.
- **Keyboard:** `J` jumps to queue, `T` to roster, `M` to map, `/` to search,
  digits 1–9 assign top queue card to roster slot N, `U` undo.
- **Accessibility:** every status conveyed by color is also conveyed by the
  status verb and a shape glyph (●▲■). Focus ring is 2px solid focus token,
  4px outline offset. All keyboard shortcuts also reachable via menu.
- **Performance:** Live board re-renders only the changed badge, not the
  whole queue. WebSocket reconnect must not flash empty state.
- **Empty / error / offline:** offline shows a banner and queues writes;
  every queued action shows pending status; reconciliation on reconnect.
- **Data refresh:** push via WebSocket; fall back to 5s poll.

## Anti-Slop Defense

- **Why this is not a template:** the route-badge motif is product-specific —
  it appears in the type face, the map markers, the empty states, and the
  URL shape (`/dispatch/r-2049`). A competitor copying the layout but not
  the badge system would lose the identity.
- **What would make it fail:** drifting to a generic SaaS palette, adding
  decorative gradients, collapsing the desktop board to mobile cards,
  using stock map tiles, replacing the slab numeric face with Inter.

## Implementation Handoff Files

This worked example pairs with the scaffolds at
`assets/scaffolds/{tokens.css, type.css, motion.css, base.html}`. Override
the family slots and color OKLCH values to the ones above. The role
structure stays; the values change.
