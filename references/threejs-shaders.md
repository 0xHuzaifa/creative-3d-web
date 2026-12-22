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

## 2. Procedural Lighting, Mood Sync & Luxury Materials

### Single Interpolated Sun Direction (Sky + Reflections + Shadows)
Never hardcode `keyLight.position` while animating a sky shader's `uSunDir` — shadows will point away from the visible sun. Drive **all three** from one interpolated vector:

```js
const _sunPos = new THREE.Vector3();
// Inside render loop after lerping skyMat.uniforms.uSunDir.value toward target.sunDir:
_sunPos.copy(skyMat.uniforms.uSunDir.value).multiplyScalar(32);
keyLight.position.copy(_sunPos);
waterMat.uniforms.uSunDir.value.copy(skyMat.uniforms.uSunDir.value);
```

Keep **interior emissives and outdoor bollards off (`0.0`) in bright daylight**, and clamp bloom threshold (`>= 0.92`) so warm interior walls never clip into chartreuse yellow-green under ACESFilmic.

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

### B. Subtle Screen-Space Film Grain + Vignette (Apply Grain **Once**)
Rather than stacking 6 expensive full-screen passes, combine vignette, mild chromatic shift (keep ≤ `0.0015`), and animated monochrome film grain (`0.025–0.04` alpha) into **one single final shader pass**. **Do not** also render a full-viewport CSS SVG `<feTurbulence>` grain overlay on top — double grain muddies shadows and wastes compositing cost.

### B2. 2D Photo-Shader Plane (Mode 2 — Zero 3D Models)
For photography-led sites wanting tactile liquid wave/RGB distortion without building any 3D geometry, render simple `PlaneGeometry` meshes mapped to the site's high-res photographs using the fragment shader in [signature-recipes.md](./signature-recipes.md#9-mode-2--2d-webgl-photo-distortion-shader-no-3d-models).

### B3. Architectural Hologram / Fresnel X-Ray Material & Section Cutaway (Mode 5)
Instead of imitating photoreal brick/sofas with primitive boxes, build an **iconic architectural maquette / digital twin** that looks deliberate beside real photography:

```js
// Smoked translucent quartz + champagne Fresnel edge glow (X-Ray / Hologram)
export function createHologramMaterial(color = 0xd7b98c, opacity = 0.22) {
  return new THREE.ShaderMaterial({
    transparent: true,
    depthWrite: false,
    side: THREE.DoubleSide,
    uniforms: {
      uColor: { value: new THREE.Color(color) },
      uOpacity: { value: opacity },
      uTime: { value: 0 },
    },
    vertexShader: /* glsl */ `
      varying vec3 vNormalW;
      varying vec3 vViewDir;
      varying vec3 vWorldPos;
      void main() {
        vec4 wp = modelMatrix * vec4(position, 1.0);
        vWorldPos = wp.xyz;
        vNormalW = normalize(mat3(modelMatrix) * normal);
        vViewDir = normalize(cameraPosition - wp.xyz);
        gl_Position = projectionMatrix * viewMatrix * wp;
      }
    `,
    fragmentShader: /* glsl */ `
      uniform vec3 uColor;
      uniform float uOpacity;
      uniform float uTime;
      varying vec3 vNormalW;
      varying vec3 vViewDir;
      varying vec3 vWorldPos;
      void main() {
        float fresnel = pow(1.0 - max(dot(normalize(vNormalW), normalize(vViewDir)), 0.0), 2.4);
        float scan = 0.88 + 0.12 * sin(vWorldPos.y * 14.0 - uTime * 2.2);
        vec3 col = uColor * (0.45 + fresnel * 1.45) * scan;
        gl_FragColor = vec4(col, clamp(uOpacity * 0.4 + fresnel * 0.72, 0.0, 0.92));
      }
    `,
  });
}

// Live architectural section-cut clipping plane (requires renderer.localClippingEnabled = true)
const sectionPlane = new THREE.Plane(new THREE.Vector3(0, -1, 0), 12); // slide constant down to slice!
material.clippingPlanes = [sectionPlane];
```

**Exploded-floor rule:** Group geometry by logical architectural layers (`poolBasin`, `groundSlab`, `salonCore`, `atriumStairs`, `upperWing`, `roofPlane`) and animate `group.position.y = baseY + explodeProgress * layerOffset` via GSAP ScrollTrigger or an interactive slider — **zero box sofas, zero dodecahedron trees.**

### B4. 3D-to-2D Projected Hotspot Pins (`⊙`)
Project 3D anchor points cleanly onto absolute HTML overlay pins once per frame inside `rAF` (never thrash `getBoundingClientRect` per pin):

```js
const _proj = new THREE.Vector3();
function updatePin(pinEl, worldPos, camera, width, height) {
  _proj.copy(worldPos).project(camera);
  const visible = _proj.z > -1 && _proj.z < 1;
  pinEl.style.opacity = visible ? '1' : '0';
  pinEl.style.pointerEvents = visible ? 'auto' : 'none';
  if (visible) {
    const x = (_proj.x * 0.5 + 0.5) * width;
    const y = (-_proj.y * 0.5 + 0.5) * height;
    pinEl.style.transform = `translate3d(${x.toFixed(1)}px, ${y.toFixed(1)}px, 0) translate(-50%, -50%)`;
  }
}
```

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

Dispose throwaway helper geometries immediately (e.g., `const tmp = new THREE.BoxGeometry(...); const edges = new THREE.EdgesGeometry(tmp); tmp.dispose();`). On teardown, deduplicate shared materials with a `Set`:

```js
export function disposeScene(scene, renderer, composer) {
  const seenMats = new Set();
  scene.traverse((obj) => {
    if (obj.geometry) obj.geometry.dispose();
    if (obj.material) {
      const materials = Array.isArray(obj.material) ? obj.material : [obj.material];
      for (const mat of materials) {
        if (seenMats.has(mat)) continue;
        seenMats.add(mat);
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
