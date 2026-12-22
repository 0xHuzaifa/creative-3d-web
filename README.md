# creative-3d-web

Build a creative website from a short brief or redesign an existing one while preserving its working features. The skill chooses between still imagery, scroll-linked footage and real-time 3D based on the subject, available assets and visitor interaction.

## Try it

Version 1.2.0 adds a [redesign workflow](references/redesign.md) for comparing a working site with a proposed or partially implemented redesign. It covers the opening view, scroll transitions, visual identity and the actions visitors depend on.

For a proposal before coding, try “Audit our existing homepage and plan a more visual version. Show what happens on the first scroll, which interactions will change and how we’ll verify the result on phones. Stop after the plan.”

- **New site** — “Use creative-3d-web to plan and build a fictional coastal residence showcase with a scroll walkthrough and an interactive floor model. No backend.”
- **Redesign** — “Revamp our existing outdoor store. Use public/trail.mp4 for the opening reveal. Keep product filters, cart and checkout working. Compare mobile before and after.”

For generated video, provide an export or an authorized generation tool. The skill includes a [shot planning and playback guide](references/cinematic-media.md) and a [scroll player](assets/scrub-video.mjs). It does not include Flow or Higgsfield access. Without footage, the agent can build a still-led version and supply a generation prompt.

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
│   ├── redesign.md                   # Baseline, research, storyboard and acceptance checks
│   ├── cinematic-media.md            # Shot planning and playback
│   ├── art-direction.md              # Palettes, typography, grid rhythm & anti-slop rules
│   ├── threejs-shaders.md            # Three.js setup, glass/water GLSL, post-processing
│   ├── motion-choreography.md        # GSAP + Lenis & Anime.js v4 patterns
│   ├── asset-media-pipeline.md       # Blender, Sculta, glTF-Transform, 3DGS & AI video
│   └── performance-qa.md             # FPS caps, culling, reduced motion & visual QA loop
├── assets/
│   ├── scrub-video.mjs               # Scroll-linked MP4 player
│   └── palettes.json                 # Ready-to-use architectural/editorial CSS palettes
└── scripts/
    └── extract_frames.py             # FFmpeg helper: WebP canvas sequence or -g 1 MP4
```

---

## Helper Script

With Python 3.9+ and FFmpeg on PATH, convert a `.mp4` / `.mov` clip (e.g., from Blender Cycles, Google Flow, or Higgsfield) into a scroll-scrubbed WebP sequence:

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
