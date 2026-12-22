# Motion Choreography (GSAP, Anime.js v4 & Lenis)

Choose **one** primary JS choreographer per project. Do not mix GSAP and Anime.js on the same elements.

---

## Stack A: GSAP + ScrollTrigger + Lenis *(Recommended for Scrollytelling)*

> **Note:** GSAP and its full plugin suite (`SplitText`, `Flip`, `MorphSVG`, `ScrollSmoother`, `ScrambleText`) are **100% free**, including for commercial use.

### 1. Exact Lenis + GSAP Ticker Sync (No Jitter)

```js
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import Lenis from 'lenis';

gsap.registerPlugin(ScrollTrigger);

const lenis = new Lenis({
  lerp: 0.09,         // Weighted, luxurious glide (0.06 heavy → 0.12 snappy)
  smoothWheel: true,
});

lenis.on('scroll', ScrollTrigger.update);

const rafTick = (time) => lenis.raf(time * 1000);
gsap.ticker.add(rafTick);
gsap.ticker.lagSmoothing(0); // Critical: prevents scroll jump after tab switch

// On teardown:
// gsap.ticker.remove(rafTick);
// lenis.destroy();
```

### 2. Signature Editorial Patterns

- **Curtain Headline Reveal (`SplitText`):**
  ```js
  import { SplitText } from 'gsap/SplitText';
  gsap.registerPlugin(SplitText);

  const split = SplitText.create('.hero-title', {
    type: 'lines,words',
    mask: 'lines', // Built-in overflow clip mask in modern SplitText
  });

  gsap.from(split.lines, {
    yPercent: 105,
    duration: 1.1,
    ease: 'power4.out',
    stagger: 0.09,
  });
  ```
- **Pinned Horizontal Gallery:**
  ```js
  const panels = gsap.utils.toArray('.gallery-panel');
  gsap.to(panels, {
    xPercent: -100 * (panels.length - 1),
    ease: 'none',
    scrollTrigger: {
      trigger: '.gallery-track',
      pin: true,
      scrub: 1,
      invalidateOnRefresh: true,
      end: () => `+=${document.querySelector('.gallery-track').scrollWidth}`,
    },
  });
  ```
- **Scroll-Driven Camera / State Path (Single-Owner Rule):** Never stack multiple independent `gsap.fromTo()` ScrollTriggers on the same state object — overlapping ranges snap during fast scrolls and anchor jumps. Use **one** ordered waypoint interpolator (with explicit holds across pinned galleries):
  ```js
  const WAYPOINTS = [
    { at: 0.0, x: 14, y: 5, z: 22, tx: 0, ty: 3, tz: 0 },
    { at: 0.35, x: -14, y: 4, z: 16, tx: -1, ty: 3, tz: 0 },
    { at: 0.55, x: -14, y: 4, z: 16, tx: -1, ty: 3, tz: 0 }, // hold across gallery
    { at: 1.0, x: 16, y: 22, z: 24, tx: 0, ty: 2, tz: 0 },
  ];

  function sampleWaypoints(progress, out) {
    const p = gsap.utils.clamp(0, 1, progress);
    let a = WAYPOINTS[0], b = WAYPOINTS[WAYPOINTS.length - 1];
    for (let i = 0; i < WAYPOINTS.length - 1; i++) {
      if (p >= WAYPOINTS[i].at && p <= WAYPOINTS[i + 1].at) {
        a = WAYPOINTS[i];
        b = WAYPOINTS[i + 1];
        break;
      }
    }
    const span = Math.max(0.0001, b.at - a.at);
    const t = (p - a.at) / span;
    for (const k of ['x', 'y', 'z', 'tx', 'ty', 'tz']) out[k] = a[k] + (b[k] - a[k]) * t;
  }

  ScrollTrigger.create({
    start: 0,
    end: 'max',
    onUpdate: (self) => sampleWaypoints(self.progress, camState),
  });
  ```
- **Completion-Signal Scroll Jumps (Never `setTimeout`):** When entering free-orbit or locking scroll after navigating to a section, pass Lenis's `onComplete` callback (and cancel if interrupted):
  ```js
  lenis.scrollTo('#hero', {
    duration: 1.2,
    onComplete: () => {
      if (pendingOrbit) setOrbitMode(true);
    },
  });
  ```
- **No-Collision Fixed-HUD Safe Zones:** Reserve space explicitly so bottom docks or right-side rails never cover headings, stats, body copy, captions, footer links, or clickable cards — and auto-hide them during opaque galleries, modals, and orbit mode:
  ```css
  :root {
    --hud-bottom-safe: 5.5rem;
    --hud-rail-safe: clamp(0rem, 9vw, 8.5rem);
  }
  .chapter {
    padding-bottom: calc(3rem + var(--hud-bottom-safe));
    padding-right: max(var(--gutter), var(--hud-rail-safe));
  }
  ```
- **Accessible Tabs (Roving `tabindex` + Arrow Keys):** Any `role="tablist"` switcher (floorplans, materials, views) must manage `tabindex` (`0` active, `-1` inactive) and handle `ArrowLeft` / `ArrowRight` / `Home` / `End`.
- **Responsive + Reduced Motion:** Wrap all ScrollTrigger code inside `gsap.matchMedia()` so desktop-only pins unmount cleanly on mobile and respect `(prefers-reduced-motion: reduce)`.
- **React/Next.js:** Use `useGSAP()` from `@gsap/react` (or `gsap.context()` + `ctx.revert()` in `useEffect` cleanup).

---

## Stack B: Anime.js v4 + Lenis *(Spring-First / Unified 3D Adapter)*

Anime.js v4 is modular/ESM-first and ships **built-in `onScroll()` / `ScrollObserver`**, native spring physics, `grid: true` 2D/3D staggers, `scrambleText()`, and a **Three.js adapter**.

### 1. Native `onScroll()` Scrubbed Timeline

```js
import { animate, onScroll, createTimeline } from 'animejs';

const tl = createTimeline({
  autoplay: onScroll({
    target: '.chapter-section',
    enter: 'bottom top',
    leave: 'top bottom',
    sync: 0.6,     // Smooth scroll catch-up
    debug: false,  // Set true while tuning thresholds
  }),
});

tl.add('.chapter-media', { scale: [1.12, 1], ease: 'outQuad' })
  .add('.chapter-copy', { y: [40, 0], opacity: [0, 1], ease: 'outExpo' }, 0);
```

### 2. Spring Micro-Interactions

```js
import { animate, createSpring } from 'animejs';

animate('.cta-arrow', {
  translateX: 6,
  ease: createSpring({ stiffness: 220, damping: 18 }),
});
```

### 3. When to Pick Anime.js v4 vs. GSAP
- Pick **GSAP** for complex multi-chapter pinned scrollytelling, horizontal scroll tracks, `SplitText` masking, and `Flip` layout morphs.
- Pick **Anime.js v4** when you want smaller modular imports, spring-first UI physics, 2D/3D grid ripples, or direct timeline syncing with Three.js objects.

---

## 4. Motion Taste & Curve Guidelines

| Motion Type | Recommended Easing | Duration |
| :--- | :--- | :--- |
| Luxury headline / architectural reveal | `power4.out` / `cubic-bezier(0.16, 1, 0.3, 1)` | `0.9s – 1.25s` |
| UI drawer / modal / tab transition | `power3.out` | `0.35s – 0.55s` |
| Subtle magnetic hover / arrow nudge | `power2.out` or gentle spring (`stiffness: 220, damping: 18`) | `0.25s – 0.4s` |
| Scroll-linked scrub | `ease: 'none'` (linearity tracks finger/wheel accurately) | Tied to scroll |

- **Animate only GPU-composited properties:** `transform`, `opacity`, `clip-path`, and shader uniforms. Never animate `width`, `height`, `top`, `left`, or heavy CSS `filter: blur()` on scroll.
- **Guide, don't hijack:** Keep pinned sections focused (1–2 per page max) and avoid locking users inside long dead-scroll zones.
