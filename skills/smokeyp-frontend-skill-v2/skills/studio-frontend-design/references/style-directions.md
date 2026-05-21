# Style Directions

Concrete starter sketches for distinct visual directions. Pick one and commit;
do not blend. Each entry includes the philosophy, the typography and color
shape, and one component snippet that demonstrates the direction's instinct.

These are starting points — the worked direction should always be more
specific than the generic name. "Neo-brutalist for a labor lawyer" is good;
"neo-brutalist" alone is not.

## 1. Editorial / Magazine

**When:** essays, longform marketing, founder letters, content-heavy product
sites, anywhere the story is the product.

**Instincts:** asymmetric grids, dropped capitals, generous prose measure
(65ch), serif display + sans body, pull-quotes that physically break the
column, image captions in a tertiary face, footnotes/marginalia.

**Type:** display = neo-grotesque sans or modern serif (Fraunces, GT Sectra,
Söhne); body = humanist sans (Inter, Söhne Lite); UI = same as body.

**Color:** paper base (oklch ~98% warm), ink text (oklch ~16%), one editorial
accent (often a desaturated red or a deep ink-blue). No gradients.

**Snippet:**
```html
<article class="editorial">
  <p class="t-eyebrow">Issue 04 · Field Notes</p>
  <h1 class="t-display" style="max-width: 14ch;">The dispatcher knows before the radio does.</h1>
  <p class="t-prose"><span class="dropcap">T</span>he hardest part of a route is the part the dispatcher already drew in their head.</p>
  <figure class="pull-quote">
    <blockquote>"You can't optimize a route you can't see."</blockquote>
    <figcaption>— L. Ortiz, dispatcher, 14 years</figcaption>
  </figure>
</article>
```

**Fails when:** centered hero, three feature cards, gradient blob.

## 2. Neo-Brutalism

**When:** tools that want personality, dev-facing products, indie SaaS,
anything where polish reads as corporate dishonesty.

**Instincts:** thick black borders (2–3px), hard shadows (no blur, offset
only), saturated single-hue accents, system mono or geometric sans, no
border-radius or aggressive 0px corners, intentional grid violations,
weight contrast over color contrast.

**Type:** display = chunky geometric sans (Space Grotesk, Geist, Departure
Mono); body = system stack; UI label = mono uppercase.

**Color:** off-white base, near-black text, one or two electric accents
(cyber-yellow #F2FF44, hot pink #FF3366). Black is the structural color.

**Snippet:**
```html
<div class="card-brut" style="border: 2px solid #000; box-shadow: 6px 6px 0 #000; padding: 1.5rem; background: #fff;">
  <p style="font-family: monospace; text-transform: uppercase; letter-spacing: 0.08em;">[ JOB · R-2049 ]</p>
  <h3 style="font-weight: 800; font-size: 1.5rem; margin: 0.5rem 0;">No-heat call · 14:32</h3>
  <button style="border: 2px solid #000; box-shadow: 4px 4px 0 #000; background: #F2FF44; padding: 0.5rem 1rem; font-weight: 700;">Dispatch →</button>
</div>
```

**Fails when:** softened with rounded corners "for friendliness", drop-shadow
gets a blur, uses more than two saturated accents.

## 3. Glassmorphism (with real depth)

**When:** spatial computing UI, gaming overlays, media-rich product surfaces,
anywhere the *content behind* the panel is meaningful.

**Instincts:** translucent panels (`backdrop-filter: blur(20px) saturate(180%)`),
visible refraction edges, layered z-depth, content that's visible through the
glass (not just a blurred gradient behind it), thin 1px white-alpha borders.

**Type:** geometric sans, lighter weights than usual; type rests *on* the
glass, not in it.

**Color:** rich photographic or generated background, glass at 8–12% alpha
over it, text in high contrast white/black depending on background luminance.

**Snippet:**
```html
<div class="glass" style="
  background: rgba(255,255,255,0.08);
  backdrop-filter: blur(24px) saturate(180%);
  -webkit-backdrop-filter: blur(24px) saturate(180%);
  border: 1px solid rgba(255,255,255,0.16);
  border-radius: 16px;
  padding: 1.5rem;
  color: white;
">
  <p style="opacity: 0.7; text-transform: uppercase; letter-spacing: 0.08em; font-size: 0.75rem;">Now playing</p>
  <h3 style="margin: 0.5rem 0 0; font-weight: 500;">Live dispatch · Region 4</h3>
</div>
```

**Fails when:** placed over a flat color (defeats the entire point), used as
decoration over no meaningful background, text contrast drops below 4.5:1.

## 4. Dark Luxury

**When:** premium financial tools, high-ticket commerce, creator-economy
dashboards, anywhere the user's money or attention is the product.

**Instincts:** deep near-black background (not pure black — oklch ~14%),
single warm metallic accent (oklch warm gold, copper, or amber), restrained
type contrast, generous negative space, very small UI labels, large numeric
displays in a light-weight display face.

**Type:** display = light-weight modern serif or geometric sans (Söhne
Schmal Leicht, GT Walsheim Light); numeric = tabular display face;
UI = compact sans, small (11–12px).

**Color:** background oklch(14% 0.01 60), surface oklch(18% 0.012 60),
accent oklch(74% 0.13 80), success oklch(70% 0.12 145).

**Snippet:**
```html
<div class="lux" style="background: oklch(14% 0.01 60); color: oklch(95% 0.01 60); padding: 3rem; border-radius: 2px;">
  <p style="text-transform: uppercase; letter-spacing: 0.12em; font-size: 11px; color: oklch(60% 0.01 60);">Quarterly · Q3</p>
  <p style="font-size: 4.5rem; font-weight: 300; margin: 0.5rem 0; letter-spacing: -0.02em;">$2.84<span style="color: oklch(74% 0.13 80);">M</span></p>
  <p style="font-size: 0.875rem; opacity: 0.7;">Across 142 active accounts.</p>
</div>
```

**Fails when:** more than one accent color, uses bright pure white text,
adds decorative gradients or glow, treats it as "just dark mode".

## 5. Bento

**When:** dense feature reveal, comparison surfaces, product pages with many
small proofs, marketing pages for tools-with-tools.

**Instincts:** non-uniform grid (a mix of 1×1, 2×1, 1×2, 2×2 tiles), each
tile is a self-contained micro-composition with its own internal direction,
clear visual rhythm where tiles vary by content type not by decoration,
restrained outer color so each tile's color reads.

**Type:** consistent across tiles; tile-internal hierarchy carries the page.

**Color:** neutral canvas, tiles use tinted surfaces (very light hue shift)
to differentiate by category without becoming a rainbow.

**Snippet:**
```html
<section class="bento" style="display: grid; grid-template-columns: repeat(4, 1fr); grid-auto-rows: 200px; gap: 1rem;">
  <div style="grid-column: span 2; grid-row: span 2; background: oklch(96% 0.04 250); padding: 1.5rem; border-radius: 16px;">Big feature</div>
  <div style="background: oklch(97% 0.03 80);  padding: 1.5rem; border-radius: 16px;">Stat</div>
  <div style="background: oklch(97% 0.03 150); padding: 1.5rem; border-radius: 16px;">Stat</div>
  <div style="grid-column: span 2; background: oklch(96% 0.04 30); padding: 1.5rem; border-radius: 16px;">Quote</div>
</section>
```

**Fails when:** all tiles are the same size (it's just a card grid),
tile contents repeat the same visual pattern (it's just a card grid with
different aspect ratios), uses bento to hide weak content.

## 6. Scrollytelling-Aware

**When:** product launches, data narratives, case studies, anywhere the
sequence of revelation is the design.

**Instincts:** sticky-positioned visual paired with stepped narrative copy,
state pinned by scroll-position via IntersectionObserver, every step has a
visual change in the pinned panel (color, data, geometry), reduced-motion
collapses to a stacked sequence with no scroll-driven motion.

**Type:** large body type for narrative (1.5rem +), tight display for stage
titles, restrained UI.

**Color:** narrative steps use semantic color (e.g., red phase, green phase)
to mark progress; pinned visual evolves through the same palette.

**Snippet (conceptual):**
```html
<section class="scrolly" style="display: grid; grid-template-columns: 1fr 1fr;">
  <div class="scrolly__steps">
    <div data-step="1" style="min-height: 80vh;">Step 1 narrative</div>
    <div data-step="2" style="min-height: 80vh;">Step 2 narrative</div>
    <div data-step="3" style="min-height: 80vh;">Step 3 narrative</div>
  </div>
  <aside class="scrolly__visual" style="position: sticky; top: 0; height: 100vh;">
    <!-- Visual state driven by IntersectionObserver on [data-step] -->
  </aside>
</section>
```

**Fails when:** the pinned visual doesn't change between steps (just decoration),
fires on mobile where pinning is fragile (use stacked sequence instead),
hijacks native scroll speed.

---

## Choosing a direction

Match the direction to the product's actual job, not to current taste:

- Editorial: the story carries the page
- Neo-brutalism: personality > polish; tools with attitude
- Glassmorphism: spatial/media context behind the panel matters
- Dark luxury: money, attention, premium positioning
- Bento: dense reveal of many small wins
- Scrollytelling: sequence is the message

If two could fit, the cheaper-to-execute one usually wins. If none fit, the
brief needs more product reality, not more style options.
