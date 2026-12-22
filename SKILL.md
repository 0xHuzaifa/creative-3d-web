---
name: creative-3d-web
description: Plan, build or redesign creative websites across industries. Use for homepage revamps, hero and scroll animation audits, interactive landing pages, cinematic storytelling, image sequences, AI video integration, Three.js, WebGL and motion design.
license: MIT
metadata:
  author: 0xhuzaifa
  version: "1.2.0"
---

# Creative 3D Web

## Start from the actual project

Inspect the working tree, project instructions, routes, manifests, lockfiles and local media. Resolve the references, assets and scripts below relative to this installed skill. Write site code and derived media into the target project.

- **New build** (installation files alone still count as empty). Infer audience, primary action and mood from the brief. Use the requested stack or a minimal suitable setup. A showcase can end in a working gallery or tour. Respect exclusions such as no backend. Establish a visual concept and prototype its hardest interaction before repeating section patterns.
- **Existing experience** (including an empty rebuild of a live site). Read [redesign workflow](references/redesign.md) before proposing changes. Trace the original hero, first scroll and signature interactions. Preserve their purpose by default. A shorter brief, less copy or a full revamp does not imply permission to silently drop them.
- **Revamp**. Run the existing app if possible. Record representative desktop and phone views and exercise its main journey before editing. Identify the highest-impact problem at each step. Map what to keep, change and verify. Reuse the framework, package manager, design tokens and components. Preserve user edits, routes, deep links, SEO, analytics, form validation, data bindings, authentication and loading/error states unless changes are requested. Scope styles and animation lifetimes to the affected views. In SSR apps render the content and poster on the server and mount effects on the client. Compare the same journey and views afterward.
- **URL only**. Inspect accessible pages when possible. Distinguish a local concept from changes to the original site. Ask for source access if in-place editing requires it.

Ask only about missing decisions that materially change scope or require permission. For a short prompt, state assumptions, outline the direction briefly and proceed through implementation when requested. Respect planning-only requests.

When research is requested, inspect relevant examples before design work using the [research method](references/redesign.md#research). For a proposal only, deliver findings, direction, section and content decisions, storyboard, technical constraints and ordered implementation steps, then stop before edits. When resuming, recover the approved plan and compare it with the current build.

## Design the first view before adding motion

Describe what visitors should notice first, what the next scroll reveals and where they can act. Choose a distinctive device drawn from the subject. A residence might move from courtyard to interior through a matching doorway. A watch can rotate to expose the movement. A booking site might keep availability immediately visible beside a still photograph. Keep the design useful with motion disabled.

Sketch the opening, midpoint and exit as compositions including actual copy, subject position, crop, navigation and touch targets. Establish type scale, contrast, spacing and an intentional change of rhythm between sections. Use [art direction](references/art-direction.md) and [palette examples](assets/palettes.json) selectively for editorial work. Follow the brand where it differs. Keep essential content in semantic HTML. Avoid invented metrics, decorative controls and generic sections with no user purpose.

## Choose the medium by what visitors can do

Inventory available assets and tools before promising a shot. Inspect a representative frame at actual display size early. Compare geometry, materials, light and scale with neighboring imagery. Replace weak assets before adding effects.

- **Fixed cinematic path or image-led site**. Read [cinematic media](references/cinematic-media.md). Use directed stills, existing footage, generated clips or pre-rendered 3D. For photorealism favor a coherent shot over a primitive model. A rendered clip cannot provide arbitrary orbit or object selection.
- **Real-time 3D**. Use a suitable model or intentional procedural art for free views, configuration or live lighting. For an explicit 3D brief without a realistic model, build a deliberate interactive study (e.g. a cutaway maquette paired with matching photographs). Clearly identify simulated views. Read [asset preparation](references/asset-media-pipeline.md) for Blender, Sculta, splats and model optimization and [scene setup](references/threejs-shaders.md) for WebGL.
- **Task-focused pages**. Keep navigation and primary actions immediate. Use native scroll, responsive imagery and local transitions where they serve the task. Add motion libraries only for needed behavior. For complex timelines consult [motion choreography](references/motion-choreography.md).

## Make interaction deterministic

For motion-led sites, storyboard the opening, first gesture, intermediate states, transitions and ending. Specify what changes with progress, what remains in view and what visitors learn. Give touch and reduced-motion equivalents. A standalone animated hero and repeated one-time fades do not fulfill a scroll storytelling brief. Keep simpler journeys direct when that fits the task.

Use one owner per animated property. Map normalized section progress to one ordered set of camera position, look target, FOV and scene states. Include explicit holds across galleries. Derive labels, active navigation and effects from the same state. Recompute on resize, font load and restored scroll. Seek directly to each waypoint in both directions.

On entering free exploration finish navigation via its completion signal, cancel stale requests on interruption and suspend scroll control of the camera. Hide obstructing overlays. Capture pointers and restrict touch gestures only on the active interaction surface. Provide a visible exit and Escape. Restore focus, page scroll and the current guided pose on exit or unmount.

Use one interpolated sun direction for sky, reflection and directional light relative to its target. Check contact shadows, exposure and glass across transitions. Apply grain once. Pause rendering behind opaque sections even when a fixed canvas remains in the viewport.

## Verify and revise

Compare the rendered journey with the brief, approved storyboard and any original site. Check hero visibility and identity, the first scroll, every signature interaction and the final action. Fix unexplained losses before declaring success. Distinguish observed behavior from source-based predictions and mark missing evidence unverified.

Use [performance and visual QA](references/performance-qa.md) for relevant checks. Run project checks and inspect the rendered site at desktop and phone sizes. Fix problems and repeat affected checks. Report what changed, how to run it, media provenance and substitutions, tests actually performed and remaining limitations. A successful build alone cannot establish visual quality.
