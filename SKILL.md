---
name: creative-3d-web
description: >-
  Design, build, or revamp award-caliber creative websites across industries using
  high-level GSAP/Motion choreography, Lenis smooth scroll, clip-path/SVG/editorial
  storytelling, optional 2D WebGL photo shaders, scroll-scrubbed cinema, and real-time
  Three.js/WebGL when genuinely warranted. Use for landing pages, homepage revamps,
  hero and scroll audits, portfolios, luxury real estate/architecture showcases,
  interactive stories, GSAP/Anime.js animations, AI video scroll, and Three.js sites.
license: MIT
compatibility: >-
  Agent Skills standard (Antigravity, Claude Code, Cursor, Codex, Gemini CLI).
  Optional scripts/extract_frames.py requires Python 3.9+ and FFmpeg on PATH.
metadata:
  author: 0xHuzaifa
  version: "1.4.0"
  category: creative-web-motion
  tags:
    - gsap
    - motion-design
    - lenis
    - animejs
    - scrollytelling
    - editorial-web
    - threejs
    - webgl
    - shaders
    - redesign
---

# Creative 3D Web

Build **memorable, award-caliber websites** — **motion-first, 3D-optional**.

> **Rule #0 — Earn the 3D.** Most Awwwards-winning sites use **zero 3D objects**. Ruthless editorial typography, cohesive photography, and choreographed GSAP/Motion storytelling routinely beat mediocre WebGL. Only ship real-time 3D when the subject *actually needs* depth, lighting, or orbiting **and** you have an asset worthy of the surrounding imagery.

---

## 1. Start From the Actual Project

Inspect the working tree, manifests, routes, lockfiles, and local media before proposing anything. Resolve skill files relative to this installed skill; write site code and derived media into the target project.

- **New build** (empty or boilerplate only). Infer audience, primary action, and mood. Use the requested stack or a minimal modern setup (e.g., Vite + TypeScript + GSAP + Lenis, or React/Next.js if requested). Respect exclusions (e.g., no backend).
- **Existing experience / Revamp** (including rebuilding a live site). Read [references/redesign.md](./references/redesign.md) before proposing changes. Run the app if possible, record desktop + phone baselines, and trace routes, SEO, analytics, forms, data bindings, auth, and loading/error states — preserve them by default. Scope styles and animation lifetimes cleanly. In SSR apps, render content and posters on the server and mount effects on the client.
- **URL only.** Inspect accessible pages when possible; distinguish a local concept from edits to the original site.

Ask only about decisions that materially change scope or spend credits. On a short brief, state brief assumptions, propose the direction, and proceed when building is requested. Respect planning-only requests and stop after the plan.

---

## 2. Choose the Lightest Mode That Looks Extraordinary

Pick **one primary mode** (optionally blending subtle secondary craft) based on the **actual assets available**:

| Mode | When to Use | Core Signature Craft | Load |
| :--- | :--- | :--- | :--- |
| **Mode 1 — High-Level GSAP & Editorial Motion *(Default)*** | Strong photos/copy, brand flagships, portfolios, SaaS, hospitality, real estate **without** a worthy `.glb` model | Clip-path aperture reveals, `SplitText` line masks, scrubbed parallax planes, pinned chapter/horizontal galleries, `Flip` shared-element morphs, SVG path/blueprint draws, scroll-velocity skew/marquee, magnetic UI | [signature-recipes.md](./references/signature-recipes.md), [motion-choreography.md](./references/motion-choreography.md) |
| **Mode 2 — 2D WebGL Photo Shaders** | Photography-led sites wanting fluid, liquid, tactile WebGL depth **with zero 3D modeling** | Plane-per-photo GLSL hover ripples, scroll-velocity RGB/wave distortion, smooth cross-fade curtain dissolves, subtle film grain | [signature-recipes.md](./references/signature-recipes.md), [threejs-shaders.md](./references/threejs-shaders.md) |
| **Mode 3 — Cinematic Media Scroll** | Supplied footage, pre-rendered 3D, or authorized AI video (e.g., Flow/Veo, Higgsfield) | Seek-optimized `-g 1` MP4 (`assets/scrub-video.mjs`) or rolling-window WebP `<canvas>` frames with DOM copy choreographed over quiet zones | [cinematic-media.md](./references/cinematic-media.md) |
| **Mode 4 — True Real-Time 3D *(Opt-In Only)*** | User explicitly wants interactive 3D/orbit/configurator **and** has a real `.glb`, Sculta architectural massing, or intentional abstract sculpture | Baked lighting or cohesive HDRI, single interpolated sun/shadow rig, Fresnel glass, curated viewpoints, opt-in Orbit mode | [threejs-shaders.md](./references/threejs-shaders.md), [asset-media-pipeline.md](./references/asset-media-pipeline.md) |
| **Mode 5 — Flagship Hybrid *(ERA × STILL/FORM Pattern)*** | Best of both worlds for luxury real estate, architecture & hardware without a photoreal `.glb` | **Photorealistic paired Day/Night layered hero** (drifting mist + `⊙` spatial hotspot pins) paired with a **dedicated sculptural 3D Digital Twin** (exploded vertical floor slices, Solid ↔ Fresnel X-Ray Hologram shader, live `THREE.Plane` section cutaway, and 3D-projected `⊙` pins linking directly to matching interior photos) | [signature-recipes.md](./references/signature-recipes.md), [threejs-shaders.md](./references/threejs-shaders.md) |

> **Fidelity Kill-Switch:** **Never** build a photorealistic building, vehicle, product, or furniture out of primitive `BoxGeometry` / `DodecahedronGeometry` blocks and place it next to photorealistic photographs. If you lack a coherent `.glb` asset, **use Mode 1/2** — OR build **Mode 5**: keep photography strictly photoreal, and present your real-time 3D explicitly as an **iconic architectural maquette / Fresnel hologram / exploded study** with crisp glowing structural edges and zero fake box sofas or pancake trees.

**One motion owner rule:** Commit to **one** primary JS choreographer (`GSAP` *or* `Anime.js v4`). Never animate the same element/property with both.

---

## 3. Design the Composition Before Writing Motion

Use [references/art-direction.md](./references/art-direction.md) and [assets/palettes.json](./assets/palettes.json) as starting points (follow the brand where it differs).

- **Opening frame first:** Sketch hero subject, focal crop, headline, eyebrow, primary action, and **quiet negative space** for text before adding any animation. Verify what is visible above the fold at `1440×900` and `390×844`.
- **Plan an intentional rhythm:** Alternate full-bleed moments, asymmetric editorial bands (`5fr / 7fr`), tight typographic statements, and at most **1–2** pinned sequences per page.
- **No-collision HUD safe zones:** If using fixed bars, bottom viewpoint docks, or chapter rails, reserve explicit `padding-inline` / `padding-bottom` safe zones (or auto-hide them during pinned galleries, modals, and free-orbit mode). **A fixed control may never cover headings, stats, body copy, image captions, footer links, or clickable cards.**
- **Motion has a job:** Repeated `opacity: 0 → 1` fade-ups do *not* count as creative motion design. Pair every chapter with **one distinct visual mechanic** (aperture reveal, parallax shear, SVG line-draw, horizontal rail, `Flip` expand, or scrubbed camera).
- **Keep critical content in semantic HTML.** Avoid invented metrics, decorative dead controls, and generic icon-grid templates.

---

## 4. Build With Deterministic Engineering

- **One owner per animated property:** Drive scrubbed camera/scene progress through **one ordered waypoint interpolator** or **one master timeline** — never stack overlapping independent `fromTo` ScrollTriggers on the same state object.
- **Sync states from one source of truth:** Derive active nav links, chapter rails, progress counters, mobile swipe indices, and dock highlights from the same active chapter/progress state. Recompute on resize, font load, and restored scroll.
- **Respect interaction boundaries:** On free-orbit/interactive stages, finish any scroll jump via its **completion signal** (never a guessed `setTimeout`), fade obstructing overlays, apply `touch-action: none` on the active surface, provide a visible Exit button + `Escape`, and restore scroll/focus cleanly.
- **WebGL & media discipline (when used):** Use **one** interpolated `sunDir` driving sky, reflection, and directional shadow-casting light together; apply film grain **once** (GLSL *or* CSS, never both); pause rendering behind opaque pinned bands; cap DPR at `2`; dispose temporary geometries (including ones fed to `EdgesGeometry`); check `prefers-reduced-motion` and `saveData`.

---

## 5. Verify Visually & Fix Real Issues

A clean build (`tsc` / `vite build`) never proves visual quality. Follow [references/performance-qa.md](./references/performance-qa.md):

1. Open the running site at **desktop (`1440×900`)** and **mobile (`390×844`)** (and short laptop viewports when testing fixed HUDs).
2. Inspect: opening frame, first scroll (forward + pause + reverse), midpoint & release of every pinned/signature sequence, every interactive state (moods, tabs + arrow keys, modals, orbit entry from footer), and final action/footer.
3. Check **content integrity**: claims match imagery and SVG diagrams (e.g., stone counts, room counts, dimensions, zero impossible claims like "column-free" above visible columns).
4. Check **console & network**: zero 404s (including `/favicon.ico`), zero JS/WebGL errors, zero redundant downloads.
5. Check **reduced motion** and **fallbacks** (no dead pinned space, full access to copy & actions).
6. Report honestly what was visually verified vs. source-checked, media provenance/substitutions, and any untested viewports.

---

## Reference Map

| File | Load When |
| :--- | :--- |
| [references/signature-recipes.md](./references/signature-recipes.md) | Copy-ready **Mode 1 (GSAP/SVG/Flip/parallax)** & **Mode 2 (2D photo shader)** craft recipes |
| [references/art-direction.md](./references/art-direction.md) | Palette, typography pairing, rhythm, Day/Dusk/Night mood theming, anti-slop bans |
| [references/motion-choreography.md](./references/motion-choreography.md) | Lenis + GSAP ticker sync, single-timeline waypoint interpolator, HUD safe zones, Anime.js v4, ARIA/mobile sync |
| [references/cinematic-media.md](./references/cinematic-media.md) | Shot briefs, generation fallback, FFmpeg commands, `assets/scrub-video.mjs` MP4 & rolling WebP canvas |
| [references/threejs-shaders.md](./references/threejs-shaders.md) | Three.js renderer setup, synced `sunDir` lighting, Fresnel glass, 2D photo shaders, post-processing, disposal |
| [references/asset-media-pipeline.md](./references/asset-media-pipeline.md) | Blender baking (`UV2`, `flipY = false`), Draco/KTX2, Sculta `.glb` limits, Gaussian Splatting |
| [references/redesign.md](./references/redesign.md) | Baseline audit, research method, before/after storyboard, and revamp comparison |
| [references/performance-qa.md](./references/performance-qa.md) | Performance budget, accessibility, regression matrix, visual QA loop |
| [assets/palettes.json](./assets/palettes.json) | Ready-to-use editorial palettes with typography and motion-feel metadata |
| [assets/scrub-video.mjs](./assets/scrub-video.mjs) | Zero-dependency seek-throttled MP4 scrub player |
| [scripts/extract_frames.py](./scripts/extract_frames.py) | FFmpeg helper for WebP frame sequences or dense-keyframe `-g 1` MP4s |
