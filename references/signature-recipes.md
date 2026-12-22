# Signature Motion Recipes (Mode 1 & Mode 2 — Zero 3D Objects Required)

Repeated `opacity: 0 → 1` fade-ups feel like a template. Give every chapter **one intentional mechanical idea** using high-level GSAP, SVG, CSS `clip-path`, `Flip`, or subtle 2D photo shaders.

> All GSAP recipes assume `gsap.registerPlugin(ScrollTrigger, SplitText, Flip)` inside `gsap.matchMedia()` so reduced-motion users and small screens stay clean.

---

## 1. Aperture Hero Reveal (`clip-path` + Counter-Scale)

Instead of fading a hero photo in, pull an architectural shutter open while the image settles subtly from `1.14 → 1.0`.

```js
gsap.set('.hero-frame', { clipPath: 'inset(14% 12% 14% 12%)' });
gsap.set('.hero-media', { scale: 1.14 });

const intro = gsap.timeline({ defaults: { ease: 'power4.out' } });
intro
  .to('.hero-frame', {
    clipPath: 'inset(0% 0% 0% 0%)',
    duration: 1.35,
  })
  .to('.hero-media', { scale: 1.0, duration: 1.65 }, 0)
  .from(
    SplitText.create('.hero-title', { type: 'lines', mask: 'lines' }).lines,
    { yPercent: 108, duration: 1.05, stagger: 0.08 },
    0.22
  )
  .from('.hero-meta, .hero-cta', { y: 18, opacity: 0, duration: 0.8, stagger: 0.08 }, 0.45);
```

*Why it wins:* Zero WebGL cost, paints fast with LCP-friendly `<img>`, and reads instantly as editorial cinema.

---

## 2. Continuous Scroll-Curtain Wipe (Pinned Chapter Hand-Off)

Transition from one full-bleed space to the next using a physical sliding curtain rather than a hard vertical seam.

```js
const layers = gsap.utils.toArray('.curtain-layer'); // position: absolute; inset: 0;
const tl = gsap.timeline({
  scrollTrigger: {
    trigger: '.curtain-stage',
    start: 'top top',
    end: () => `+=${layers.length * 95}%`,
    pin: true,
    scrub: 0.85,
    invalidateOnRefresh: true,
  },
});

layers.slice(1).forEach((layer) => {
  const img = layer.querySelector('img');
  tl.fromTo(
    layer,
    { clipPath: 'inset(100% 0% 0% 0%)' },
    { clipPath: 'inset(0% 0% 0% 0%)', ease: 'none', duration: 1 }
  ).fromTo(img, { scale: 1.14, yPercent: 4 }, { scale: 1.0, yPercent: 0, ease: 'none', duration: 1 }, '<');
});
```

---

## 3. Layered Depth Parallax (Zero Canvas)

Pair foreground photography, hairline architectural captions, and background bands at subtly different `yPercent` speeds so flat photography acquires physical depth.

```js
gsap.utils.toArray('[data-parallax]').forEach((el) => {
  const speed = Number(el.dataset.parallax) || 12; // e.g., -12, 8, 18
  gsap.fromTo(
    el,
    { yPercent: -speed },
    {
      yPercent: speed,
      ease: 'none',
      scrollTrigger: {
        trigger: el.closest('section') || el,
        start: 'top bottom',
        end: 'bottom top',
        scrub: true,
      },
    }
  );
});
```

*Tip:* Wrap images inside `overflow: hidden` with `scale(1.18)` so moving edges never expose blank gaps.

---

## 4. Scroll-Linked SVG Blueprint / Line Draw

Turn floorplans, route maps, product schematics, or monograms into live drafting moments as the user scrolls.

```js
gsap.utils.toArray('.blueprint-line').forEach((path) => {
  const len = path.getTotalLength();
  gsap.set(path, { strokeDasharray: len, strokeDashoffset: len });
  gsap.to(path, {
    strokeDashoffset: 0,
    ease: 'none',
    scrollTrigger: {
      trigger: path.closest('svg'),
      start: 'top 80%',
      end: 'center 42%',
      scrub: 0.7,
    },
  });
});
```

*Bonus:* Pair with `data-step` coordinate labels fading in as `strokeDashoffset` crosses each milestone.

---

## 5. `Flip` Shared-Element Gallery → Fullscreen Lightbox / Dossier

Morph any plate/product card smoothly into a full detail sheet without jarring route cuts.

```js
import { Flip } from 'gsap/Flip';

function openPlate(cardImg, modalTarget, modalEl) {
  const state = Flip.getState(cardImg);
  modalTarget.appendChild(cardImg);
  modalEl.showModal();
  Flip.from(state, {
    duration: 0.75,
    ease: 'expo.inOut',
    absolute: true,
    scale: true,
  });
}
```

Restore `cardImg` back into its original parent with `Flip.getState()` / `Flip.from()` on `close` (and restore focus to the opener button).

---

## 6. Scroll-Velocity Marquee & Subtle Skew

Give horizontal index tickers and editorial strips tactile physical inertia tied to Lenis/ScrollTrigger velocity — clamped tightly so typography stays legible.

```js
const skewTo = gsap.quickTo('.velocity-skew', 'skewX', { duration: 0.45, ease: 'power3.out' });

ScrollTrigger.create({
  onUpdate: (self) => {
    const clamped = gsap.utils.clamp(-5, 5, self.getVelocity() / -360);
    skewTo(clamped);
  },
});
```

---

## 7. Magnetic Pointer Buttons (Desktop Fine Pointers Only)

```js
if (window.matchMedia('(pointer: fine) and (prefers-reduced-motion: no-preference)').matches) {
  document.querySelectorAll('.magnetic').forEach((btn) => {
    const xTo = gsap.quickTo(btn, 'x', { duration: 0.35, ease: 'power3.out' });
    const yTo = gsap.quickTo(btn, 'y', { duration: 0.35, ease: 'power3.out' });

    btn.addEventListener('pointermove', (e) => {
      const r = btn.getBoundingClientRect();
      xTo((e.clientX - (r.left + r.width / 2)) * 0.24);
      yTo((e.clientY - (r.top + r.height / 2)) * 0.24);
    });
    btn.addEventListener('pointerleave', () => { xTo(0); yTo(0); });
  });
}
```

---

## 8. Pinned Horizontal Gallery *With* Mobile Swipe Counter Sync

Always pair desktop GSAP pinning with a working mobile scroll-snap counter so the slide indicator never freezes at `01 / 04` on phones.

```js
const plates = document.querySelectorAll('.space-plate');
const counterEl = document.getElementById('spaces-current');
const fillEl = document.getElementById('spaces-progress-fill');

const updateCounter = (progress) => {
  const clamped = Math.max(0, Math.min(1, progress));
  const idx = Math.min(plates.length, Math.max(1, Math.floor(clamped * plates.length) + 1));
  counterEl.textContent = String(idx).padStart(2, '0');
  fillEl.style.transform = `scaleX(${(1 / plates.length + clamped * (1 - 1 / plates.length)).toFixed(4)})`;
};

// Mobile native horizontal snap gallery
const viewport = document.getElementById('spaces-viewport');
viewport.addEventListener(
  'scroll',
  () => {
    if (window.innerWidth > 768) return;
    const max = viewport.scrollWidth - viewport.clientWidth;
    if (max > 0) updateCounter(viewport.scrollLeft / max);
  },
  { passive: true }
);
```

---

## 9. Mode 2 — 2D WebGL Photo Distortion Shader (No 3D Models!)

When you want *liquid, tactile WebGL energy* directly on **real photographs** (like Lusion / Codrops showcases) without building any 3D geometry:

```glsl
// Fragment shader: subtle scroll-velocity wave + RGB edge drift + hover lens
uniform sampler2D uTexture;
uniform float uVelocity;  // clamped -1..1 from Lenis / ScrollTrigger
uniform float uHover;     // 0..1 eased on pointerenter/leave
uniform vec2 uMouse;      // 0..1 UV coordinates
varying vec2 vUv;

void main() {
  vec2 uv = vUv;
  float wave = sin(uv.y * 10.0 + uVelocity * 3.0) * 0.006 * uVelocity;
  vec2 toMouse = uv - uMouse;
  float lens = smoothstep(0.32, 0.0, length(toMouse)) * uHover * 0.025;
  uv += vec2(wave, 0.0) - toMouse * lens;

  float shift = abs(uVelocity) * 0.0035 + uHover * 0.0018;
  float r = texture2D(uTexture, uv + vec2(shift, 0.0)).r;
  float g = texture2D(uTexture, uv).g;
  float b = texture2D(uTexture, uv - vec2(shift, 0.0)).b;

  gl_FragColor = vec4(r, g, b, 1.0);
}
```

*Keep distortion subtle:* If copy sits near the image, cap `uVelocity` shift at `0.004` so photographs still read as crisp editorial art, not warped memes. Always keep the underlying `<img>` accessible (`alt`, SEO, fallback when WebGL is unavailable).

---

## 10. Mode 5 — Paired Day/Night Crossfade Hero + Spatial Hotspot Pins (`⊙`)

Inspired by *ERA Residence*: keep architecture **100% photorealistic** while giving instant atmosphere control and interactive spatial exploration — **no heavy 3D download required above the fold**.

- Generate or shoot **two matched renders** from the exact same camera angle (`hero-day.jpg` + `hero-night.jpg`).
- Stack both full-bleed inside the hero frame; crossfade `opacity` smoothly when toggling `data-mood="day" | "dusk" | "night"` (zero layout shift, instant visual reward!).
- Float subtle pulsing circular hotspot buttons (`button.hotspot-pin`, `aria-expanded`) at percentage coordinates over key architectural moments (Pool, Cantilever, Salon). Clicking reveals a compact plate card or smoothly scrolls/flies to that matching view in the 3D Architectural Twin.
- Add a slow, soft CSS radial mist/cloud layer drifting across the sky (`pointer-events: none`) and a rotating minimalist circular emblem mark for unmistakable editorial polish.
