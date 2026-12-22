# Cinematic media from brief to browser

## Source a coherent set

Start with user-provided, rights-cleared assets. Inspect dimensions, subject, focal point and usable crop. If needed and available, use an authorized image tool to produce a master still, then use it as a reference for other views. For stock, verify usage rights and save source and credit requirements. Use responsive image sizes, explicit dimensions and useful alt text. Prioritize the opening image and defer below-fold media.

For a requested cinematic sequence, check for a connected video generator or supplied export. Use authorized tools within the agreed budget. Get permission before spending credits or uploading private material. Flow and Higgsfield are possible external production tools. This skill includes no provider account or API client.

Prepare a shot brief that doubles as a generation prompt. Specify duration, framing at start and end, one camera move, motion of the subject, light, continuity constraints, and space for live text. Supply matching start/end stills where supported. Example for a residence:

> 5 seconds, continuous wide eye-level dolly forward from the shaded limestone courtyard to the open oak doorway. End just inside with the reflecting pool framed by the doorway. Preserve the reference facade, three bays, straight verticals and late afternoon shadows. Only the water moves. Keep the left third dark and quiet for type. No cuts, lettering, people or changing geometry.

Inspect start, middle, end and reverse playback for drift, flicker, mutations or baked text. Check the vertical crop separately. For a product, lock silhouette, finish and markings against the reference. For factual demonstrations, prefer real footage or UI captures.

If generation fails or access is missing, finish a still-led version using available images or original illustration, collapse unused scroll space and provide the prompt, intended file path and integration step. Never request a missing file at runtime. Describe which assets actually exist.

## Pick playback

- Ambient footage runs independently of scroll. Use a muted inline loop, poster, accessible pause control and pause when hidden. Respect reduced motion and data saving before loading.
- For a reversible camera move use a seekable encode or frames. Run the following from the project with SKILL pointing to the installed skill. Python 3.9+ and FFmpeg on PATH are needed for conversion only. Use fresh output paths because the helper overwrites files and old frames can remain.

~~~sh
python "$SKILL/scripts/extract_frames.py" shot.mp4 --mode mp4 --gop 1 --fps 24 --width 1280 --out public/tour.mp4
# Alternative for a five-second shot
python "$SKILL/scripts/extract_frames.py" shot.mp4 --mode webp --fps 24 --width 1280 --out public/tour-frames
~~~

Check actual bytes and final frame. The default WebP cap truncates after 150 frames. Lower fps to fit the full duration or adjust the cap deliberately.

## Connect the MP4

Copy [scrub-video.mjs](../assets/scrub-video.mjs) beside the client code. Use a dedicated decorative video without src, sources, controls or autoplay. Layer it over a matching responsive poster image. Give both absolute inset 0, width and height 100%, object-fit cover and the same object-position inside a sized relative stage. Respect video[hidden] in CSS. Keep copy above both. Use a sticky stage only while motion is enabled and footage is usable. Keep the default section at normal height. For a native scroll implementation:

~~~js
import { mountScrub } from './scrub-video.mjs'

function connectTour(section, stage, video) {
  const player = mountScrub(video, '/tour.mp4')
  function measure() {
    const travel = section.offsetHeight - stage.offsetHeight
    player.update(travel > 0 ? -section.getBoundingClientRect().top / travel : 0)
  }
  const visibility = new MutationObserver(() => {
    section.classList.toggle('scrubbing', !video.hidden)
    measure()
  })
  visibility.observe(video, { attributes: true, attributeFilter: ['hidden'] })
  const resize = new ResizeObserver(measure)
  resize.observe(section)
  resize.observe(stage)
  window.addEventListener('scroll', measure, { passive: true })
  measure()
  return () => {
    visibility.disconnect()
    resize.disconnect()
    window.removeEventListener('scroll', measure)
    section.classList.remove('scrubbing')
    player.destroy()
  }
}
~~~

For example, use a 100svh stage and apply height 250svh to .scrubbing with position sticky and top 0 on its stage. Keep ancestors free of scroll traps. Mount near the viewport and call cleanup on teardown. With an existing scrub timeline feed player.update(progress) directly instead of adding another scroll driver. Check byte-range support, seek latency and reverse motion on target devices. Dense keyframes increase file size.

## Canvas alternative

Frame files start at frame_0001.webp. Map clamped progress p to 1 + round(p * (count - 1)) using the actual count. Fetch the first frame and a small rolling window around the latest target. Limit concurrent decodes, ignore stale completions, release evicted bitmaps and retain the last good frame during misses. A decoded 1280 × 720 RGBA frame costs about 3.5 MiB. Avoid decoding a whole sequence at once. Redraw on resize with capped pixel ratio and cover scaling. Test low bandwidth, missing frames and poster-only mode.
