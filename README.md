# creative-3d-web

An open-source **Agent Skill** (`SKILL.md`) for designing and engineering award-caliber, high-performance 3D and motion-driven websites — built for **Three.js / WebGL**, **GLSL shaders**, **GSAP** / **Anime.js v4**, **Lenis**, **Blender / Sculta** asset pipelines, and **scroll-scrubbed media**.

Designed for the [Agent Skills open standard](https://agentskills.io) so it works out of the box across **Antigravity**, **Claude Code**, **Cursor**, **Codex**, and **Gemini CLI**.

---

## What This Skill Teaches Your Agent

- **Taste & Art Direction** — Editorial luxury palettes, variable-font + technical-mono pairings, whitespace pacing, and explicit anti-slop bans.
- **3D Scene & Shader Craft** — ACESFilmic tone mapping, PBR glass (`transmission`), procedural noise/water/dissolve GLSL shaders, selective bloom + grain, zero-GC render loops, and GPU disposal.
- **Scroll Choreography** — Exact **Lenis + GSAP ScrollTrigger** wiring (`SplitText`, pinned horizontal galleries, `matchMedia`) and **Anime.js v4** (`onScroll()` + Three.js adapter + springs).
- **Asset & Media Pipelines** — **Blender Cycles** baked lightmaps (`UV2`, `flipY = false`, Draco + KTX2), **Sculta** agent-driven parametric `.glb` massing (with honest UV/bake limits), **3D Gaussian Splatting**, and **WebP canvas frame scrubbing** vs. `-g 1` keyframe MP4 encoding.
- **Performance & Visual QA** — DPR capping (`max 2`), `IntersectionObserver` culling, non-blocking canvas fade-ins, `prefers-reduced-motion` fallbacks, and desktop + mobile screenshot verification.

---

## Install

### Option 1 — Via `skills` CLI (after publishing to GitHub)

```bash
npx skills add 0xhuzaifa/creative-3d-web
```

### Option 2 — Manual Install

Copy this folder into your agent's skills directory:

- **Antigravity (workspace):** `.agents/skills/creative-3d-web/`
- **Antigravity (global):** `~/.gemini/config/skills/creative-3d-web/`
- **Claude Code:** `.claude/skills/creative-3d-web/`
- **Cursor:** `.cursor/skills/creative-3d-web/` *(or reference `SKILL.md` in project rules)*

---

## Repository Layout

```text
creative-3d-web/
├── SKILL.md                          # Core router, workflow & guardrails
├── README.md                         # Human docs & install instructions
├── LICENSE                           # MIT License
├── references/
│   ├── art-direction.md              # Palettes, typography, grid rhythm & anti-slop rules
│   ├── threejs-shaders.md            # Three.js setup, glass/water GLSL, post-processing
│   ├── motion-choreography.md        # GSAP + Lenis & Anime.js v4 patterns
│   ├── asset-media-pipeline.md       # Blender, Sculta, glTF-Transform, 3DGS & AI video
│   └── performance-qa.md             # FPS caps, culling, reduced motion & visual QA loop
├── assets/
│   └── palettes.json                 # Ready-to-use architectural/editorial CSS palettes
└── scripts/
    └── extract_frames.py             # FFmpeg helper: WebP canvas sequence or -g 1 MP4
```

---

## Helper Script

Convert any `.mp4` / `.mov` clip (e.g., from Blender Cycles, Google Flow, or Higgsfield) into a buttery scroll-scrubbed WebP sequence:

```bash
python scripts/extract_frames.py input.mp4 --out public/frames --mode webp --fps 24 --width 1280 --quality 80
```

Preview the exact FFmpeg command without executing it:

```bash
python scripts/extract_frames.py input.mp4 --out public/frames --mode webp --dry-run
```

Encode a single dense-keyframe MP4 instead (when you can't serve individual images):

```bash
python scripts/extract_frames.py input.mp4 --out public/hero-scrub.mp4 --mode mp4 --gop 1 --width 1280
```

---

## Pairs Well With

- [`greensock/gsap-skills`](https://github.com/greensock/gsap-skills) — Deep API reference for GSAP plugins
- [`cloudai-x/threejs-skills`](https://github.com/cloudai-x/threejs-skills) — Granular Three.js module references
- [`donmccurdy/glTF-Transform`](https://github.com/donmccurdy/glTF-Transform) — CLI/SDK for Draco, Meshopt & KTX2 compression
- [`wrong-nebula/sculta`](https://github.com/wrong-nebula/sculta) — Lightweight Rust headless B-rep/CSG modeling engine for AI agents
- [`darkroomengineering/lenis`](https://github.com/darkroomengineering/lenis) — Smooth inertial scroll library

---

## Publishing Checklist

1. Push the contents of this folder to a public GitHub repository at `https://github.com/0xhuzaifa/creative-3d-web`.
2. Test installation locally: `npx skills add ./creative-3d-web`.
3. Submit/index on community directories (e.g., `skills.sh`, `agentskills.io`).

---

## License

MIT — use, fork, adapt, and share freely.
