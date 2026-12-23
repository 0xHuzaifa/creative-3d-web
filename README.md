# creative-3d-web

Version 1.5.0 starts with the audience, available material and the decision a visitor needs to make. For open briefs the agent compares several compositions before choosing motion or rendering techniques. Redesigns preserve requested features and check the result against earlier attempts.

For a fresh direction, include the previous attempt or its design notes and identify anything worth keeping. Separate sessions may have no access to earlier work.

## Try It

- “Build a personal site for a software and AI engineer. Keep my portrait and let visitors try a verified project. Compare different ways to introduce the work.”
- “Design an interactive oral history archive. The recordings and transcripts are the primary material. Make discovery work equally well without sound.”
- “Redesign our store. Keep filters and checkout working. Explore a new way to compare products on phones.”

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
├── SKILL.md                          # Design and implementation workflow
├── README.md                         # Human docs & install instructions
├── LICENSE                           # MIT License
├── references/
│   ├── architecture.md               # Optional physical architecture studies
│   ├── signature-recipes.md          # Motion and photo shader techniques
│   ├── art-direction.md              # Concept selection and differentiation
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

The optional conversion script requires Python 3.9+ and FFmpeg on PATH.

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
