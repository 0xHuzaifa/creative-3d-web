# creative-3d-web

Build an award-caliber creative website from a short brief or redesign an existing one while preserving its working features. **Motion-first, 3D-optional** — it picks the lightest medium that actually looks extraordinary:

1. **Mode 1 — High-Level GSAP & Editorial Motion *(Default — zero 3D)*** — Clip-path aperture reveals, `SplitText` line masks, scrubbed parallax, pinned curtain wipes, `Flip` shared-element morphs, SVG line-draws, velocity skew, and magnetic UI.
2. **Mode 2 — 2D WebGL Photo Shaders** — Subtle GLSL wave/lens/RGB distortion directly on real photographs (no 3D models needed).
3. **Mode 3 — Cinematic Media Scroll** — Supplied footage, pre-rendered 3D, or authorized AI video converted to a seekable `-g 1` MP4 (`assets/scrub-video.mjs`) or rolling WebP canvas frames.
4. **Mode 4 — True Real-Time 3D *(Opt-in only)*** — Used only when a worthy `.glb`, Sculta massing, or intentional abstract sculpture exists (or interactive 3D is explicitly requested).
5. **Mode 5 — Flagship Hybrid *(ERA × STILL/FORM Pattern)*** — Photorealistic paired Day/Night layered hero (drifting mist + `⊙` spatial hotspot pins) paired with a dedicated sculptural 3D Digital Twin (exploded vertical floor slices, Solid ↔ Fresnel X-Ray Hologram shader, live `THREE.Plane` section cutaway, and 3D-projected `⊙` pins linking back to real photos).

## What's New in v1.4.0

- **Mode 5 — Flagship Hybrid (`ERA × STILL/FORM`):** Real-world pattern learned from inspecting *ERA Residence* and *STILL / FORM* — keep hero photography 100% photorealistic with paired Day/Night renders + `⊙` spatial pins, and present real-time Three.js as an intentional **exploded maquette / Fresnel X-Ray hologram / live section cutaway** rather than fake box furniture.
- **Added GLSL Hologram, `THREE.Plane` Section-Cut & 3D→2D Pin Projection snippets** in [`references/threejs-shaders.md`](references/threejs-shaders.md).
- **Added Paired Day/Night Hero & Spatial Hotspot recipe** in [`references/signature-recipes.md`](references/signature-recipes.md).

## What's New in v1.3.0

- **Motion-first routing:** Stops agents from forcing blocky `BoxGeometry` scenes next to real photography.
- **[`references/signature-recipes.md`](references/signature-recipes.md):** 9 copy-ready high-level GSAP, SVG, `Flip`, mobile-synced gallery, and 2D photo-shader recipes.
- **Concrete reliability snippets:** Single-owner waypoint interpolator, Lenis `onComplete` orbit transitions, fixed-HUD safe zones, ARIA tab arrow keys, `sunDir ↔ keyLight` sync, single-grain enforcement, and deduplicated GPU disposal.
- **Updated [`assets/palettes.json`](assets/palettes.json):** Editorial motion metadata (`ease`, `lenisLerp`, `tempo`, `recommendedMode`).
- **Safer [`assets/scrub-video.mjs`](assets/scrub-video.mjs):** Safer end-frame clamp (`duration - 1 / 24`) for 24 fps encodes.

---

## Try It

- **New site (no 3D needed):** *"Use creative-3d-web to build a luxury coastal residence showcase using our photos in public/images with high-level GSAP scroll choreography and blueprint line draws. No backend."*
- **2D photo shader:** *"Build a photography portfolio using Mode 2 subtle WebGL ripple and scroll-velocity distortion on the gallery plates."*
- **Redesign:** *"Revamp our existing store homepage. Keep product filters, cart and checkout working. Compare desktop and mobile before and after."*
- **Plan only:** *"Audit our existing homepage and plan a more visual version. Show what happens on the first scroll, which interactions will change and how we'll verify it on phones. Stop after the plan."*

For generated video, provide an export or an authorized generation tool. This skill includes a [shot planning & playback guide](references/cinematic-media.md) and a [scroll player](assets/scrub-video.mjs); it does not include Flow or Higgsfield accounts or APIs.

---

## Install

### Via `skills` CLI

```bash
npx skills add 0xHuzaifa/creative-3d-web
```

### Manual Install

Copy this folder into your agent's skills directory:

- **Antigravity (workspace):** `.agents/skills/creative-3d-web/`
- **Antigravity (global):** `~/.gemini/config/skills/creative-3d-web/`
- **Claude Code:** `.claude/skills/creative-3d-web/`
- **Cursor:** `.cursor/skills/creative-3d-web/` *(or reference `SKILL.md` in project rules)*

---

## Repository Layout

```text
creative-3d-web/
├── SKILL.md                          # Core 4-mode router, workflow & guardrails
├── README.md                         # Human docs & install instructions
├── LICENSE                           # MIT License
├── references/
│   ├── signature-recipes.md          # Copy-ready Mode 1 (GSAP/SVG/Flip) & Mode 2 (photo shader) recipes
│   ├── art-direction.md              # Palettes, typography, grid rhythm & anti-slop rules
│   ├── motion-choreography.md        # Lenis + GSAP, waypoint interpolator, HUD safe zones, Anime.js v4
│   ├── redesign.md                   # Baseline audit, research, storyboard & acceptance checks
│   ├── cinematic-media.md            # Shot planning, generation fallback & playback
│   ├── threejs-shaders.md            # Optional WebGL setup, sunDir sync, glass/water GLSL, disposal
│   ├── asset-media-pipeline.md       # Blender, Sculta, glTF-Transform & 3DGS
│   └── performance-qa.md             # Perf caps, accessibility, regression matrix & visual QA
├── assets/
│   ├── palettes.json                 # Editorial palettes with typography & motion metadata
│   └── scrub-video.mjs               # Zero-dependency seek-throttled MP4 scrub player
└── scripts/
    └── extract_frames.py             # FFmpeg helper: WebP canvas sequence or -g 1 MP4
```

---

## Helper Script

With Python 3.9+ and FFmpeg on `PATH`, convert an `.mp4` / `.mov` clip into a scroll-scrubbed WebP sequence or dense-keyframe MP4:

```bash
# WebP frame sequence (best scrub feel)
python scripts/extract_frames.py input.mp4 --out public/frames --mode webp --fps 24 --width 1280 --quality 80

# Single dense-keyframe MP4 (-g 1)
python scripts/extract_frames.py input.mp4 --out public/hero-scrub.mp4 --mode mp4 --gop 1 --width 1280

# Preview FFmpeg command without executing
python scripts/extract_frames.py input.mp4 --out public/frames --mode webp --dry-run
```

---

## Pairs Well With

- [`greensock/gsap-skills`](https://github.com/greensock/gsap-skills) — Deep API reference for GSAP plugins
- [`cloudai-x/threejs-skills`](https://github.com/cloudai-x/threejs-skills) — Granular Three.js module references
- [`donmccurdy/glTF-Transform`](https://github.com/donmccurdy/glTF-Transform) — CLI/SDK for Draco, Meshopt & KTX2 compression
- [`wrong-nebula/sculta`](https://github.com/wrong-nebula/sculta) — Lightweight Rust headless B-rep/CSG modeling engine for AI agents
- [`darkroomengineering/lenis`](https://github.com/darkroomengineering/lenis) — Smooth inertial scroll library

---

## License

MIT — use, fork, adapt, and share freely.
