# Optional studies for physical architecture

Use only the parts that match the actual place, materials and visitor task. These examples share an aesthetic. Do not use the collection as a page outline.

## 1. Visual Archetypes

| Archetype | Surface & Mood | Best Suited For | Reference Inspiration |
| :--- | :--- | :--- | :--- |
| **Obsidian Monolith** | Deep charcoal/ink (`#0B0C0E`), muted stone (`#9E9B95`), controlled warm-bronze or ice-blue light source | Futuristic towers, flagship real estate, luxury tech hardware | *Hubtown*, *Lusion* |
| **Warm Travertine Editorial** | Limestone/linen (`#F3EFEA`), espresso ink (`#191715`), antique brass accent (`#9B7E52`), generous whitespace | Residential architecture, boutique villas, interiors, studios | *OH Architecture*, *Casa di Solare* |
| **Architectural Blueprint** | Slate paper (`#EAECEF` or `#0F141A`), hairline `1px` technical rules, crisp coordinates, restrained cobalt/vermilion accent | Masterplans, spatial systems, modular design showcases | Technical drafting monographs |

---

## 2. Typography Pairing System

Pair **two contrasting voices** + **one optional technical accent**:

1. **Display Headline** — High-contrast editorial serif (e.g., *Cormorant Garamond*, *Instrument Serif*, *Playfair Display*, *Fraunces*) OR sculptural neo-grotesk / variable font (e.g., *Syne*, *Space Grotesk*, *Clash Display*, *Plus Jakarta Sans*). Use tight tracking (`-0.02em` to `-0.04em`) and generous scale (`clamp(3rem, 8vw, 7.5rem)`).
2. **Body / UI** — Clean, highly legible grotesque (e.g., *Inter*, *DM Sans*, *Manrope*, *Satoshi*). Keep line length `45ch–65ch` and line-height `1.5–1.65`.
3. **Technical / Architectural Specs** — Crisp monospace (e.g., *JetBrains Mono*, *IBM Plex Mono*, *Space Mono*) for coordinates, floor areas, elevations, and frame indices (e.g., `4,280 SQ FT · N 25°11'`). Set `tabular-nums`, uppercase, `letter-spacing: 0.08em–0.14em`, `11px–13px`.

**Rule:** Always render headlines, body copy, navigation, and specs in **semantic HTML/DOM** layered cleanly above or alongside the `<canvas>` — never rasterize essential UI text into WebGL textures unless creating a purely decorative shader effect.

---

## 3. Spatial Grid, Rhythm & Framing

- **Whitespace is luxury.** Aim for 35–50% open breathing room on hero and editorial bands.
- **Hairline structure:** Use subtle `1px` rules (`rgba(currentColor, 0.12)`) rather than heavy drop shadows or thick card borders.
- **Asymmetric editorial pacing:** Alternate full-bleed moments (hero canvas, wide architectural frame) with tight, asymmetric two-column story bands (`5fr / 7fr`) and one pinned horizontal gallery.
- **Consistent corner language:** Architectural sites look sharpest with crisp `0px` or ultra-subtle `2px–4px` radii — avoid chunky `24px` pill cards everywhere.

---

## 4. Day / Dusk / Night Mood Transitions

Real estate & architectural sites shine when lighting doubles as interaction. Tie a single mood state (`day` | `dusk` | `night`) to **CSS custom properties** *and* **Three.js uniforms** simultaneously:

- Background fog/clear color
- Key light elevation, color temperature, and intensity
- HDRI / environment rotation & exposure (`toneMappingExposure`)
- Window emissive intensity (cool sky reflection by day → warm amber glow `~2700K` at dusk/night)
- UI foreground ink & hairline rule opacity (maintain WCAG AA contrast `>= 4.5:1` in every mood!)

---

## 5. Anti-Slop Ban List

Never include these unless the user explicitly asks for them:

- Generic purple/magenta-to-cyan neon gradients or glowing wireframe grids
- Rainbow bloom or cranked `UnrealBloomPass` intensity (> `0.45` destroys luxury photography)
- Centered cookie-cutter SaaS hero with 3 identical rounded icon cards directly beneath
- Cluttered listing-portal search bars, fake price badges, or loud "BUY NOW!" banners on a design showcase
- Elastic/bouncy easing (`bounce`, excessive `back.out`) on architectural serif titles
- Low-contrast `#777` body copy over busy moving backgrounds (always add a subtle scrim or reposition copy)
- Fake unskippable 5-second loading spinners blocking HTML before the page appears

## Paired Day/Night Crossfade Hero + Spatial Hotspot Pins (`⊙`)

Inspired by *ERA Residence*: keep architecture **100% photorealistic** while giving instant atmosphere control and interactive spatial exploration — **no heavy 3D download required above the fold**.

- Generate or shoot **two matched renders** from the exact same camera angle (`hero-day.jpg` + `hero-night.jpg`).
- Stack both full-bleed inside the hero frame; crossfade `opacity` smoothly when toggling `data-mood="day" | "dusk" | "night"` (zero layout shift, instant visual reward!).
- Float subtle pulsing circular hotspot buttons (`button.hotspot-pin`, `aria-expanded`) at percentage coordinates over key architectural moments (Pool, Cantilever, Salon). Clicking reveals a compact plate card or smoothly scrolls/flies to that matching view in the 3D Architectural Twin.
- Add a slow, soft CSS radial mist/cloud layer drifting across the sky (`pointer-events: none`) and a rotating minimalist circular emblem mark for unmistakable editorial polish.

### B3. Architectural Hologram / Fresnel X-Ray Material & Section Cutaway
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
