---
description: Audit a frontend design, generated UI, or implementation brief for AI-slop and production gaps.
argument-hint: "[file path or design description]"
---

# Audit Frontend Design

Run the `studio-frontend-design` skill in audit mode against the supplied
design, brief, or local files. Lead with findings ordered by severity
(CRITICAL → HIGH → MEDIUM → LOW), then list concrete fixes using the review
language from `references/studio-quality-gates.md`
("the smallest fix that changes the result is...").

Check for:

- Generic / unnamed art direction
- Template hero, repeating card grids, centered-everything layouts
- Weak typographic hierarchy and missing role separation
- Missing interaction states (loading, empty, error, disabled, focus, reduced-motion)
- Accessibility gaps (keyboard path, contrast, focus visibility, target size)
- Responsive risks (mobile behavior undefined, viewport-scaled font sizes)
- Fake or placeholder content
- Decorative clutter without semantic load
- Implementation ambiguity (no tokens, no component inventory, no QA list)

When filesystem access is available and the user provides paths, run the
deterministic audit script first to surface fast signal:

```bash
python3 scripts/audit_frontend_brief.py <path>
```

The script flags slop language, missing required concepts, default-Tailwind
palette density, centered-alignment overuse, uniform card grids,
Lucide-only iconography, placeholder copy, and hex-color sprawl. Use
`--fail-threshold N` to tune the exit-code gate.

If the script cannot run, perform the same checks by reading the files
manually and applying the same heuristics.

Codex invocation alias: `$studio-frontend-design` (this command is the
audit-shaped entry into the same skill).
