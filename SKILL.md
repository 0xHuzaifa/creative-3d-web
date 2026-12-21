---
name: creative-3d-web
description: >-
  Architect and build award-caliber, high-performance 3D and motion-driven websites
  combining Three.js/WebGL, custom GLSL shaders, GSAP ScrollTrigger or Anime.js v4,
  Lenis smooth scroll, Blender/Sculta 3D asset pipelines, scroll-scrubbed canvas
  sequences, and editorial luxury typography. Use this skill when the user asks to
  design or build a creative 3D website, interactive real estate or architecture
  showcase, WebGL hero experience, scrollytelling landing page, Awwwards-style
  portfolio, or asks how to combine Three.js, shaders, GSAP, Anime.js, Blender,
  Sculta, or AI video on the web.
license: MIT
compatibility: >-
  Works across agents supporting the Agent Skills standard (Antigravity, Claude Code,
  Cursor, Codex, Gemini CLI). Helper script requires Python 3.9+ and FFmpeg for
  video-to-frame conversion.
metadata:
  author: 0xhuzaifa
  version: "1.0.0"
  category: frontend-3d-design
  tags:
    - threejs
    - webgl
    - gsap
    - animejs
    - lenis
    - shaders
    - scrollytelling
    - architecture
    - real-estate
    - blender
    - sculta
---

# Creative 3D Web

A practical runbook for building **editorial, award-caliber 3D and motion-driven websites** without turning them into slow, bloated, or generic AI templates.

> **Core philosophy:** *Pacing and restraint beat gimmickry.* One unforgettable 3D or scroll centerpiece surrounded by museum-grade typography, intentional lighting, and locked 60 FPS motion beats five competing canvases every time.

---

## Quick Decision Router

Choose the lightest pipeline that achieves the creative goal:

| Creative Goal | Recommended Pipeline | Read Before Coding |
| :--- | :--- | :--- |
| Sculptural, brutalist, or glass-volume hero (abstract real estate, flagship brand, SaaS) | **Pure Three.js** (procedural geometry + PBR glass + GLSL shaders + ACESFilmic) | `references/threejs-shaders.md` |
| Crisp modernist / parametric architectural massing built via agent code | **Sculta** (`.glb` export) + **Three.js** (HDRI lighting & shaders) | `references/asset-media-pipeline.md` |
| Photorealistic pre-construction house / interior walkthrough | **Blender Cycles** (baked GI/AO lightmaps → Draco + KTX2 `.glb`) + **Three.js** | `references/asset-media-pipeline.md` |
| Existing physical property capture | **3D Gaussian Splatting** (`.spz`/`.sog` streamed in Three.js/Spark) | `references/asset-media-pipeline.md` |
| Photorealistic cinematic reveal (no real-time object picking needed) | **AI video** (e.g. Google Flow/Veo, Higgsfield) or **Blender render** → **WebP `<canvas>` sequence** (90–150 frames) | `references/asset-media-pipeline.md` |
| Complex pinned scrollytelling, horizontal galleries, masked headlines | **GSAP + ScrollTrigger + `SplitText` + Lenis** *(GSAP & plugins are free incl. commercial use)* | `references/motion-choreography.md` |
| Lightweight spring-first UI + unified DOM/Three.js scroll timeline | **Anime.js v4** (`onScroll()`, `ScrollObserver`, Three.js adapter) + **Lenis** | `references/motion-choreography.md` |

**Hard rule:** Commit to **one** primary JS animation choreographer (`GSAP` *or* `Anime.js v4`). Never animate the same DOM property with both libraries.

---

## End-to-End Build Workflow

### 1. Lock Art Direction First
Read `references/art-direction.md` before writing HTML or CSS.
- Define **brand mood**, **color tokens** (pick or adapt a preset from `assets/palettes.json`), **display + body + technical-mono font pairing**, and **whitespace rhythm**.
- Never put critical headings, specs, or body copy *inside* a WebGL `<canvas>` — keep them in semantic HTML/DOM for crisp rendering, SEO, and accessibility.
- Ban generic defaults: no purple/cyan neon grids, no default flat white Three.js lighting, no bouncing rubber easings on luxury editorial copy.

### 2. Choose & Prepare the 3D / Media Centerpiece
Read `references/asset-media-pipeline.md` when loading models or video.
- Enforce **1–2 signature visual moments** (e.g., one persistent scroll-linked WebGL canvas *or* one hero canvas plus one framed looping video / WebP scrub reveal).
- For `.glb` assets: optimize with `glTF-Transform` (Draco/Meshopt + KTX2 textures), keep target budget under **6–10 MB** total for hero scenes.
- Never bind scroll directly to a standard MP4's `video.currentTime` — use `scripts/extract_frames.py` to build a **WebP canvas frame sequence** (or re-encode with `-g 1` dense keyframes when single-file delivery is required).

### 3. Build the Scene with Cinematic Polish
Read `references/threejs-shaders.md`.
- Always configure `outputColorSpace = THREE.SRGBColorSpace`, `toneMapping = THREE.ACESFilmicToneMapping`, and `setPixelRatio(Math.min(window.devicePixelRatio, 2))`.
- Ground objects with baked AO/lightmaps, HDRI reflections, or contact shadows. Add **subtle** post-processing (controlled bloom, vignette, film grain) instead of raw ungraded renders.
- Pre-allocate `Vector3`/`Matrix4`/`Quaternion` outside `requestAnimationFrame` to avoid garbage-collection stutter.

### 4. Choreograph Scroll & Micro-Interactions
Read `references/motion-choreography.md`.
- Sync **Lenis** inertial scroll (`lerp: 0.08–0.1`) cleanly into GSAP's ticker (`lagSmoothing(0)`) or drive Anime.js v4 `onScroll()`.
- Use **curtain mask reveals** (`overflow: hidden` + `yPercent: 100 → 0`), subtle image-scale parallax, and **curated camera viewpoints** ("guide, don't dump" — don't trap users inside uncontrolled orbit controls).
- Wrap all scroll animations in `prefers-reduced-motion` checks and clean up contexts/observers on unmount or route change.

### 5. Verify Performance & Visual Craft
Read `references/performance-qa.md` and run every check before finishing:
1. Build passes with zero console/WebGL errors or shader compile warnings.
2. HTML renders immediately with a **non-blocking** progressive canvas fade-in (no 5-second unskippable splash screens).
3. Offscreen WebGL loops pause via `IntersectionObserver`; GPU geometries, materials, textures, and renderers dispose cleanly.
4. Inspect screenshots at **desktop (`1440×900`)** and **mobile (`390×844`)**, checking typography hierarchy, contrast, scroll-stop frames, canvas resize integrity, and mobile fallback rendering.

---

## Supporting Files

| File | Load When |
| :--- | :--- |
| [references/art-direction.md](./references/art-direction.md) | Choosing palette, typography, editorial grid, layout pacing, and anti-slop rules |
| [references/threejs-shaders.md](./references/threejs-shaders.md) | Writing Three.js scene setup, PBR glass, GLSL shaders, post-processing, or disposal code |
| [references/motion-choreography.md](./references/motion-choreography.md) | Wiring Lenis, GSAP ScrollTrigger/`SplitText`/`Flip`, or Anime.js v4 `onScroll()`/Three.js adapter |
| [references/asset-media-pipeline.md](./references/asset-media-pipeline.md) | Working with Blender baking, Sculta B-rep massing, `glTF-Transform`, Gaussian Splatting, AI video, or frame scrubbing |
| [references/performance-qa.md](./references/performance-qa.md) | Auditing FPS, mobile fallbacks, reduced motion, memory leaks, or visual QA screenshots |
| [assets/palettes.json](./assets/palettes.json) | Picking ready-to-use luxury/architectural/modern CSS custom-property palettes |
| [scripts/extract_frames.py](./scripts/extract_frames.py) | Converting a video clip into a scroll-safe WebP image sequence or dense-keyframe MP4 via FFmpeg |
