# Three.js Scene Craft & Shaders

Build scenes that look like **art-directed photography**, not raw WebGL demos.

---

## 1. Baseline Renderer Configuration

```js
import * as THREE from 'three';

const renderer = new THREE.WebGLRenderer({
  canvas,
  antialias: true,
  alpha: true,
  powerPreference: 'high-performance',
});

renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
renderer.setSize(window.innerWidth, window.innerHeight);
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.05;
```

**Why these matter:**
- `Math.min(dpr, 2)` protects 4K/high-DPI phones from rendering 9x unnecessary pixels.
- `SRGBColorSpace` prevents washed-out Blender bakes and dull PBR albedos.
- `ACESFilmicToneMapping` rolls highlights softly like cinema film instead of clipping white harshly.

---

## 2. Procedural Lighting & Luxury Materials

### Environment Lighting (Without Giant HDR Files)
For lightweight scenes, synthesize a soft architectural studio/sky environment with `PMREMGenerator` + `RoomEnvironment` (from `three/examples/jsm/environments/RoomEnvironment.js`), or load one compact `.hdr` (≤ 1–2 MB, 1K resolution).

### Architectural PBR Recipes

| Surface | Material | Key Settings |
| :--- | :--- | :--- |
| **Architectural Glass** | `MeshPhysicalMaterial` | `transmission: 0.92`, `roughness: 0.06`, `ior: 1.5`, `thickness: 0.4`, subtle cool/warm tint. *(Note: avoid stacking many transmissive meshes on mobile; use `transparent` + Fresnel shader fallback.)* |
| **Travertine / Concrete** | `MeshStandardMaterial` | `roughness: 0.85–0.95`, `metalness: 0.0`, subtle procedural noise bump/roughness map. |
| **Brushed Bronze / Brass** | `MeshStandardMaterial` | `color: 0x9b7e52`, `metalness: 0.9`, `roughness: 0.28–0.38`. |
| **Dark Obsidian Water** | Custom `ShaderMaterial` | Low-amplitude simplex/sine vertex ripples, Fresnel reflection mix, subtle specular glints driven by `uTime` and `uMouse`. |
| **Blender-Baked Interior** | `MeshBasicMaterial` | `map: bakedTexture` (`flipY = false`, `colorSpace = SRGBColorSpace`) — zero live shadow cost, silky 60 FPS. |

---

## 3. Custom GLSL Patterns Worth Using

### A. Noise-Based Architectural Dissolve / Transition
Pass `uProgress` (`0.0 → 1.0`) from GSAP ScrollTrigger or Anime.js `onScroll()`. Discard fragments below a smooth noise threshold and illuminate a thin emissive edge (`smoothstep(edge, edge + 0.04, n)`), giving continuous spatial transitions between chapters (inspired by *Hubtown* and *Igloo Inc.*).

### B. Subtle Screen-Space Film Grain + Vignette
Rather than stacking 6 expensive full-screen passes, combine vignette, mild chromatic shift (keep ≤ `0.0015`), and animated monochrome film grain (`0.025–0.04` alpha) into **one single final shader pass**. Film grain immediately breaks sterile digital banding on dark gradients.

### C. Zero-GC Render Loops & `InstancedMesh`
- Repeat elements (window louvers, facade fins, floating dust motes, structural columns) **must** use `THREE.InstancedMesh` instead of hundreds of individual meshes — keeps draw calls tiny.
- **Never** allocate `new THREE.Vector3()`, `new THREE.Matrix4()`, or `new THREE.Color()` inside `requestAnimationFrame`:

```js
// Allocate once outside the loop
const _targetPos = new THREE.Vector3();
const _lookAt = new THREE.Vector3();

function tick() {
  _targetPos.set(camState.x, camState.y, camState.z);
  camera.position.lerp(_targetPos, 0.08);
  camera.lookAt(_lookAt.set(camState.tx, camState.ty, camState.tz));
  renderer.render(scene, camera);
}
```

### D. Fast Raycasting on Complex Meshes
For interactive architectural hover/picking over high-poly `.glb` models, install `three-mesh-bvh` (`computeBoundsTree()`) to keep pointer picking instantaneous.

---

## 4. Post-Processing Budget

- **Desktop:** 1 selective/subtle Bloom pass (`threshold: 0.9`, `strength: 0.15–0.32`, `radius: 0.45`) + 1 combined Grain/Vignette/ToneMap pass.
- **Mobile / Low-Power:** Skip `EffectComposer` entirely or cap to half-res; rely on ACESFilmic tone mapping, crisp lighting, and subtle CSS film grain overlay.
- **Never** exceed 2–3 passes for a real-time marketing/design website.

---

## 5. Clean Disposal (SPA / Route Changes / Hot Reload)

Always dispose GPU resources when tearing down a scene:

```js
export function disposeScene(scene, renderer, composer) {
  scene.traverse((obj) => {
    if (obj.geometry) obj.geometry.dispose();
    if (obj.material) {
      const materials = Array.isArray(obj.material) ? obj.material : [obj.material];
      for (const mat of materials) {
        for (const value of Object.values(mat)) {
          if (value && value.isTexture) value.dispose();
        }
        mat.dispose();
      }
    }
  });
  composer?.dispose();
  renderer?.dispose();
}
```
