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
- **Scroll-Driven Three.js Camera Path:** Animate a plain JS state object (`camState = { x, y, z, tx, ty, tz, uProgress }`) inside a scrubbed `gsap.timeline()`, then smoothly `lerp` the real Three.js camera toward `camState` in your render loop.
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
