# Asset & Media Pipeline (Blender, Sculta, 3DGS & Video)

---

## 1. Blender → Three.js (Photorealistic ArchViz Gold Standard)

For realistic architectural interiors or pre-construction houses, **do not compute heavy global illumination live in the browser.** Bake it offline in Blender Cycles:

1. **Clean & Decimate:** Keep topology lean; remove hidden interior faces behind closed walls.
2. **Dual UV Maps:** `UVMap` (base textures) + non-overlapping `UV2` (lightmap, with 16–32 px island margin to prevent bleeding).
3. **Bake in Cycles:** Diffuse indirect lighting, shadows, and ambient occlusion into HDR/PNG lightmaps.
4. **Optimize with `glTF-Transform`:**
   ```bash
   npx @gltf-transform/cli optimize input.glb output.glb \
     --compress draco \
     --texture-compress ktx2
   ```
5. **Load Correctly in Three.js:**
   - Set `bakedTexture.flipY = false;` (mandatory for Blender glTF exports!)
   - Set `bakedTexture.colorSpace = THREE.SRGBColorSpace;`
   - Apply `THREE.MeshBasicMaterial({ map: bakedTexture })` so shading costs nearly zero GPU time.

---

## 2. Sculta (`wrong-nebula/sculta`) — Agent-Native Procedural Architecture

[Sculta](https://github.com/wrong-nebula/sculta) is a tiny (~1.7–2.3 MB native / ~0.8 MB WASM), pure-Rust headless B-rep/CSG modeling engine built for AI agents (CLI, WASM, MCP).

**Use Sculta when:**
- Generating crisp **modernist / brutalist massing** procedurally via code: cantilevered concrete slabs, boolean window/door cutouts, columns, courtyard walls, stairs, pavilions.
- Exporting clean `.glb` (with basic PBR `mat()` colors, roughness, metallic, `KHR_materials_transmission` glass) or `.step` CAD files without installing Blender.

**Know its hard limits (do NOT force Sculta into these jobs):**
- **No Cycles/AO lightmap baking** — handle mood/lighting in Three.js via HDRI/PMREM, directional sun, and contact shadows.
- **No organic sculpting, foliage, realistic furniture, rigging, or keyframe animation.**
- **UV limitation:** `unwrap()` uses LSCM normalized into `[0, 1]²`, which distorts texel density across differently sized faces. Prefer solid PBR materials (`mat()`), glass, and brushed metal — or apply triplanar/world-scale shading inside Three.js instead of repeating brick/wood image textures.
- **GLB drops** vertex colors (`COLOR_0`), skin weights, animations, and complex node hierarchies. Keep exported meshes lean to avoid WASM/browser memory spikes.

---

## 3. 3D Gaussian Splatting (3DGS)

Best strictly for **real, existing physical properties** captured via drone/video — not fictional design prototypes.
- Compress captures (`.spz` / `.sog`) and stream LOD chunks via Three.js/Spark so large multi-room properties stay mobile-safe.
- Layer invisible low-poly collision/hotspot meshes on floors and doorways so users can click rooms or teleport cleanly.

---

## 4. AI Video (Google Flow / Veo, Higgsfield) & Scroll-Scrubbed Canvas Sequences

Use AI video **sparingly as editorial cinema**, never as a replacement for real WebGL interaction:
- **Sweet spot:** 1 short (`4–6s`) muted ambient loop inside an editorial frame, **OR** 1 scroll-scrubbed reveal sequence (`90–150` WebP frames).
- **Watch for AI archviz hallucinations:** warped window mullions, drifting staircases, inconsistent reflections between shots. Inspect frame-by-frame before shipping.

### Why Raw MP4 Scrubbing Stutters (and Both Fixes)

Standard web MP4s compress inter-frame deltas (sparse keyframes). Mapping scroll directly to `video.currentTime` forces expensive reverse seeks and stalls badly in **Safari and mobile browsers**.

| Fix | Command / Helper | Trade-off |
| :--- | :--- | :--- |
| **Option 1 — WebP Canvas Sequence *(Best feel)*** | `python scripts/extract_frames.py clip.mp4 --out public/frames --mode webp --fps 24 --width 1280` | Buttery instant forward/reverse scrub, zero seek penalty. Keep **90–150 frames max** so iOS Safari memory doesn't crash. |
| **Option 2 — Dense-Keyframe MP4 *(Single file)*** | `python scripts/extract_frames.py clip.mp4 --out public/scrub.mp4 --mode mp4 --gop 1 --width 1280` | Single HTTP request with byte-range streaming, but file size grows **4×–8×** (`-g 1` = every frame is an I-frame). |

### Canvas Sequence Drawing Rules
- Size `<canvas>` using `Math.min(window.devicePixelRatio, 2)` and redraw on resize using `cover` math (aspect-preserving fill).
- Preload frame `0` first so the hero paints instantly; stream/preload remaining frames in progressive batches in the background.
- On mobile or slow networks, skip high-res sequences or fall back cleanly to the crisp poster frame (`frame_0001.webp`) plus subtle CSS/GSAP parallax.
