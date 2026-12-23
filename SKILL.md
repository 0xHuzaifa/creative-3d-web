---
name: creative-3d-web
description: >-
  Plan, build and redesign distinctive websites across industries. Use for
  creative direction, interactive experiences, scroll storytelling, motion
  design, cinematic media, GSAP, WebGL, Three.js and visual regression reviews.
license: MIT
metadata:
  author: 0xHuzaifa
  version: "1.5.0"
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

Begin with what this audience should see, understand and do. Choose the design before looking up techniques. A request for creativity, premium quality or 3D describes a goal, not a particular visual style.

## 1. Start From the Actual Project

Inspect the working tree, manifests, routes, lockfiles, and local media before proposing anything. Resolve skill files relative to this installed skill; write site code and derived media into the target project.

- **New build** (empty or boilerplate only). Infer audience, primary action, and mood. Use the requested stack or a minimal modern setup (e.g., Vite + TypeScript + GSAP + Lenis, or React/Next.js if requested). Respect exclusions (e.g., no backend).
- **Existing experience / Revamp** (including rebuilding a live site). Read [references/redesign.md](./references/redesign.md) before proposing changes. Run the app if possible, record desktop + phone baselines, and trace routes, SEO, analytics, forms, data bindings, auth, and loading/error states — preserve them by default. Scope styles and animation lifetimes cleanly. In SSR apps, render content and posters on the server and mount effects on the client.
- **URL only.** Inspect accessible pages when possible; distinguish a local concept from edits to the original site.

Ask only about decisions that materially change scope or spend credits. On a short brief, state brief assumptions, propose the direction, and proceed when building is requested. Respect planning-only requests and stop after the plan.

---

## 2. Develop distinct directions

Read [art direction](references/art-direction.md) before selecting a palette, effect or layout. Identify the actual subject, available evidence, visitor decision and explicit constraints. For a redesign separate valued features from rejected experiments. Keep requested identity and motion even when changing the surrounding composition.

For open briefs, sketch three competing concepts internally. Vary the opening composition, organizing idea, content order and visitor interaction. Reject superficial variants. For a specific approved direction work within it. Explain the chosen idea briefly and proceed without adding an approval step. For planning requests show the alternatives and tradeoffs.

Compare with available previous attempts. When asked for another design, change the underlying experience, preserving requested anchors. If the same design would work for an unrelated client by replacing names and photos, revise it before coding. Never infer spatial imagery from figurative words like architecture, platform, layers or ecosystem.

## 3. Choose implementation techniques after the concept

- Use semantic HTML and responsive CSS for content and actions. For interactive demonstrations implement the actual state change. Use truthful sample data and identify simulations.
- For scroll or gesture sequences consult [motion choreography](references/motion-choreography.md). Select individual [motion recipes](references/signature-recipes.md) only where they express the storyboard. Avoid applying a different effect to every section by quota.
- For footage, frame sequences or image generation consult [cinematic media](references/cinematic-media.md). For shader effects or real-time scenes use [Three.js](references/threejs-shaders.md) and [asset preparation](references/asset-media-pipeline.md). Match the fidelity of surrounding assets. Use an intentional study or a different medium if a credible model is unavailable.
- Only for actual physical places or explicitly requested spatial studies, consult [architectural examples](references/architecture.md). The examples are independent options.
- Verify the opening and first interaction at desktop and phone sizes before extending the design. Reserve space for fixed controls, keep content accessible and avoid invented claims.

## 4. Build With Deterministic Engineering

- **One owner per animated property:** Drive scrubbed camera/scene progress through **one ordered waypoint interpolator** or **one master timeline** — never stack overlapping independent `fromTo` ScrollTriggers on the same state object.
- **Sync states from one source of truth:** Derive active nav links, chapter rails, progress counters, mobile swipe indices, and dock highlights from the same active chapter/progress state. Recompute on resize, font load, and restored scroll.
- **Respect interaction boundaries:** On free-orbit/interactive stages, finish any scroll jump via its **completion signal** (never a guessed `setTimeout`), fade obstructing overlays, apply `touch-action: none` on the active surface, provide a visible Exit button + `Escape`, and restore scroll/focus cleanly.
- **WebGL & media discipline (when used):** For outdoor scenes use **one** interpolated `sunDir` driving sky, reflection, and directional shadow-casting light together; apply film grain **once** (GLSL *or* CSS, never both); pause rendering behind opaque pinned bands; cap DPR at `2`; dispose temporary geometries (including ones fed to `EdgesGeometry`); check `prefers-reduced-motion` and `saveData`.

---

## 5. Verify Visually & Fix Real Issues

A clean build (`tsc` / `vite build`) never proves visual quality. Follow [references/performance-qa.md](./references/performance-qa.md):

1. Open the running site at **desktop (`1440×900`)** and **mobile (`390×844`)** (and short laptop viewports when testing fixed HUDs).
2. Inspect: opening frame, first scroll (forward + pause + reverse), midpoint & release of every pinned/signature sequence, every interactive state (moods, tabs + arrow keys, modals, orbit entry from footer), and final action/footer.
3. Compare the rendered opening, first gesture and midpoint with the selected concept and any rejected version. Check that claims match the visible evidence. Correct generic substitutions or repeated patterns before delivery.
4. Check **console & network**: zero 404s (including `/favicon.ico`), zero JS/WebGL errors, zero redundant downloads.
5. Check **reduced motion** and **fallbacks** (no dead pinned space, full access to copy & actions).
6. Report honestly what was visually verified vs. source-checked, media provenance/substitutions, and any untested viewports.

---

## Reference Map

| File | Load When |
| :--- | :--- |
| [references/signature-recipes.md](./references/signature-recipes.md) | Individual GSAP, SVG and photo shader techniques |
| [references/art-direction.md](./references/art-direction.md) | Concept selection, composition and differentiation |
| [references/motion-choreography.md](./references/motion-choreography.md) | Lenis + GSAP ticker sync, single-timeline waypoint interpolator, HUD safe zones, Anime.js v4, ARIA/mobile sync |
| [references/cinematic-media.md](./references/cinematic-media.md) | Shot briefs, generation fallback, FFmpeg commands, `assets/scrub-video.mjs` MP4 & rolling WebP canvas |
| [references/threejs-shaders.md](./references/threejs-shaders.md) | Three.js renderer setup, synced `sunDir` lighting, Fresnel glass, 2D photo shaders, post-processing, disposal |
| [references/asset-media-pipeline.md](./references/asset-media-pipeline.md) | Blender baking (`UV2`, `flipY = false`), Draco/KTX2, Sculta `.glb` limits, Gaussian Splatting |
| [references/redesign.md](./references/redesign.md) | Baseline audit, research method, before/after storyboard, and revamp comparison |
| [references/performance-qa.md](./references/performance-qa.md) | Performance budget, accessibility, regression matrix, visual QA loop |
| [assets/palettes.json](./assets/palettes.json) | Optional architectural color studies after direction is chosen |
| [assets/scrub-video.mjs](./assets/scrub-video.mjs) | Zero-dependency seek-throttled MP4 scrub player |
| [scripts/extract_frames.py](./scripts/extract_frames.py) | FFmpeg helper for WebP frame sequences or dense-keyframe `-g 1` MP4s |
