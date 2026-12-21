# Art Direction & Anti-Slop Rules

Visual craft separates award-winning creative websites from generic "AI landing pages." Lock these decisions **before** touching Three.js or GSAP.

---

## 1. Visual Archetypes (Pick One, Commit Fully)

| Archetype | Surface & Mood | Best Suited For | Reference Inspiration |
| :--- | :--- | :--- | :--- |
| **Obsidian Monolith** | Deep charcoal/ink (`#0B0C0E`), muted stone (`#9E9B95`), controlled warm-bronze or ice-blue light source | Futuristic towers, flagship real estate, luxury tech hardware | *Hubtown*, *Lusion* |
| **Warm Travertine Editorial** | Limestone/linen (`#F3EFEA`), espresso ink (`#191715`), antique brass accent (`#9B7E52`), generous whitespace | Residential architecture, boutique villas, interiors, studios | *OH Architecture*, *Casa di Solare* |
| **Architectural Blueprint** | Slate paper (`#EAECEF` or `#0F141A`), hairline `1px` technical rules, crisp coordinates, restrained cobalt/vermilion accent | Masterplans, spatial systems, modular design showcases | Technical drafting monographs |

---

## 2. Typography Pairing System

Pair **two contrasting voices** + **one optional technical accent**:

1. **Display Headline** — High-contrast editorial serif (e.g., *Cormorant Garamond*, *Instrument Serif*, *Playfair Display*, *Fraunces*) OR sculptural neo-grotesk / variable font (e.g., *Syne*, *Space Grotesk*, *Clash Display*, *Plus Jakarta Sans*). Use tight tracking (`-0.02em` to `-0.04em`) and generous scale (`clamp(3rem, 8vw, 7.5rem)`).
2. **Body / UI** — Clean, highly legible grotesque (e.g., *Inter*, *DM Sans*, *Manrope*, *Satoshi*). Keep line length `45ch–65ch` and line-height `1.5–1.65`.
3. **Technical / Architectural Specs** — Crisp monospace (e.g., *JetBrains Mono*, *IBM Plex Mono*, *Space Mono*) for coordinates, floor areas, elevations, and frame indices (e.g., `4,280 SQ FT · N 25°11'`). Set `tabular-nums`, uppercase, `letter-spacing: 0.08em–0.14em`, `11px–13px`.

**Rule:** Always render headlines, body copy, navigation, and specs in **semantic HTML/DOM** layered cleanly above or alongside the `<canvas>` — never rasterize essential UI text into WebGL textures unless creating a purely decorative shader effect.

---

## 3. Spatial Grid, Rhythm & Framing

- **Whitespace is luxury.** Aim for 35–50% open breathing room on hero and editorial bands.
- **Hairline structure:** Use subtle `1px` rules (`rgba(currentColor, 0.12)`) rather than heavy drop shadows or thick card borders.
- **Asymmetric editorial pacing:** Alternate full-bleed moments (hero canvas, wide architectural frame) with tight, asymmetric two-column story bands (`5fr / 7fr`) and one pinned horizontal gallery.
- **Consistent corner language:** Architectural sites look sharpest with crisp `0px` or ultra-subtle `2px–4px` radii — avoid chunky `24px` pill cards everywhere.

---

## 4. Day / Dusk / Night Mood Transitions

Real estate & architectural sites shine when lighting doubles as interaction. Tie a single mood state (`day` | `dusk` | `night`) to **CSS custom properties** *and* **Three.js uniforms** simultaneously:

- Background fog/clear color
- Key light elevation, color temperature, and intensity
- HDRI / environment rotation & exposure (`toneMappingExposure`)
- Window emissive intensity (cool sky reflection by day → warm amber glow `~2700K` at dusk/night)
- UI foreground ink & hairline rule opacity (maintain WCAG AA contrast `>= 4.5:1` in every mood!)

---

## 5. Anti-Slop Ban List

Never include these unless the user explicitly asks for them:

- Generic purple/magenta-to-cyan neon gradients or glowing wireframe grids
- Rainbow bloom or cranked `UnrealBloomPass` intensity (> `0.45` destroys luxury photography)
- Centered cookie-cutter SaaS hero with 3 identical rounded icon cards directly beneath
- Cluttered listing-portal search bars, fake price badges, or loud "BUY NOW!" banners on a design showcase
- Elastic/bouncy easing (`bounce`, excessive `back.out`) on architectural serif titles
- Low-contrast `#777` body copy over busy moving backgrounds (always add a subtle scrim or reposition copy)
- Fake unskippable 5-second loading spinners blocking HTML before the page appears
