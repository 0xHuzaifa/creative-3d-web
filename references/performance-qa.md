# Performance & Visual QA Checklist

Run through **every** item before calling a creative 3D website finished.

---

## 1. Loading & Progressive Rendering
- [ ] **Non-blocking first paint:** Semantic HTML, navigation, and hero headline render immediately. Never hide the whole page behind an unskippable splash screen while a 3D model downloads.
- [ ] **Smooth canvas fade-in:** Start the `<canvas>` at `opacity: 0` with a matching architectural background tone/poster, then fade cleanly to `1` once the first frame is ready.
- [ ] **Asset budget:** Target `< 1 MB` for pure procedural Three.js scenes, `< 6–10 MB` for baked `.glb` archviz heroes, `< 5–8 MB` total for a WebP scrub sequence.

---

## 2. Runtime Performance Hygiene
- [ ] `renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2))`
- [ ] **Offscreen culling:** Use `IntersectionObserver` to pause `requestAnimationFrame` when a non-persistent hero canvas scrolls out of view.
- [ ] **No per-frame allocations:** Vectors, matrices, and quaternions allocated once outside the loop.
- [ ] **Resize safety:** Debounced/clean resize listener updates `camera.aspect`, `camera.updateProjectionMatrix()`, `renderer.setSize()`, composer size, and `ScrollTrigger.refresh()`.
- [ ] **GPU disposal:** All geometries, materials, textures, and composers disposed on unmount / route switch.
- [ ] **Post-processing budget:** ≤ 2–3 passes on desktop; simplified or skipped on narrow mobile viewports.

---

## 3. Accessibility & Motion Safety
- [ ] Respect **`prefers-reduced-motion: reduce`**: disable inertial Lenis smoothing, scroll pins, and aggressive camera swoops; display calm, legible static/faded states.
- [ ] Maintain **WCAG AA contrast (`>= 4.5:1`)** for body text and UI labels across *every* mood mode (Day / Dusk / Night) and over WebGL/video frames.
- [ ] Keyboard navigation reaches all interactive controls (mood switcher, camera viewpoints, inquiry modal) with visible focus rings.
- [ ] Critical text lives in the DOM — never trapped exclusively inside `<canvas>`.
- [ ] Provide a graceful **WebGL fallback** (curated still render or CSS atmospheric gradient) if WebGL context creation fails or is lost (`webglcontextlost`).

---

## 4. Visual QA Loop (Desktop + Mobile)
Open the live app in a real browser and inspect screenshots at:
1. **Desktop Hero (`1440×900`)** — Check composition, lighting depth, headline balance, navigation clarity, and canvas framing.
2. **Mid-Scroll Chapters (`1440×900`)** — Verify pinned transitions, horizontal gallery alignment, camera angles, no overlapping text, no clipped `SplitText` descenders.
3. **Interactive States** — Test mood/lighting toggle (e.g., Day/Dusk/Night), camera viewpoint switches, hover states, and modal/drawer open states.
4. **Mobile (`390×844`)** — Confirm zero horizontal overflow, readable typography scale, comfortable tap targets (`>= 44×44px`), and smooth scroll without stuck pins.
5. **Console Cleanliness** — Zero JS runtime errors, zero WebGL warnings, zero missing textures or 404 assets.

## Regression checks for interactive pages

For redesigns use the [original journey and approved storyboard](redesign.md) as the comparison. Run these checks at equivalent content positions because page heights can change.

| Check | What to compare |
| --- | --- |
| Opening | Fresh load at the top, then after fonts and assets settle. Check the actual subject, brand, heading and primary action for cropping, obstruction or an empty stage. |
| First gesture | Scroll slowly, pause midway, reverse and continue. Verify what moves, stays anchored and hands off to the next section. Repeat with touch. |
| Signature sequence | Compare entry, middle and release. Drag or scroll backward and confirm the intended state returns. A timed fade that completes while scrolling is paused cannot demonstrate progress-linked motion. |
| Visual evidence | Identify where each key claim is demonstrated. Check whether a visitor can recognize the subject, distinguish the offerings and find the next action without reading every paragraph. |
| Completion | Follow the original conversion path and verify state, destination and feedback. Repeat using keyboard and reduced motion. |

For reported losses, check whether the intended component actually mounts, whether animations target visible elements and whether a fallback accidentally runs on capable devices. Record which viewport and motion settings produced the result.

- Inspect the shortest supported viewport, enlarged type and long labels. Reserve space for fixed controls, safe-area insets and sticky headers. Check overlaps at chapter boundaries and while menus or exploration controls are open.
- Start fresh, refresh mid-page, reverse quickly, jump via navigation and interrupt transitions. At identical progress verify camera, labels, lighting and active controls agree. Test orbit entry from the footer, drag, zoom, exit and normal touch scrolling afterward.
- Swipe galleries on mobile and verify counters track the visible slide. Exercise tab arrow keys, focus restoration and keyboard access. Compare claims, counts and labels against diagrams, images and actual data.
- Block media, disable WebGL and enable reduced motion separately. Check that content stays reachable without empty pinned space. Inspect the network for unnecessary downloads. Revisit routes to catch duplicate listeners, rendering loops and leaked GPU resources.
- For redesigns compare baseline and final views and rerun the original primary journey. Record untested devices and unavailable browser checks explicitly.
