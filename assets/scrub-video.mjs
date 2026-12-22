// Decorative, silent, seek-optimized video. Keep a real poster image beneath it.
export function mountScrub(video, src) {
  const motion = matchMedia('(prefers-reduced-motion: reduce)')
  let progress = 0, raf = 0, active = false, failed = false

  function seek() {
    raf = 0
    const duration = video.duration
    if (!active || video.seeking || !Number.isFinite(duration) || duration <= 0) return
    const target = progress * Math.max(0, duration - 1 / 24)
    if (Math.abs(video.currentTime - target) > 0.001) video.currentTime = target
    else if (video.hidden && video.readyState >= 2) video.hidden = false
  }
  function schedule() {
    if (active && !raf) raf = requestAnimationFrame(seek)
  }
  function stop() {
    active = false
    cancelAnimationFrame(raf)
    raf = 0
    video.hidden = true
    video.removeAttribute('src')
    video.load()
  }
  function fail() {
    if (!active) return
    failed = true
    stop()
  }
  function sync() {
    if (failed || motion.matches || navigator.connection?.saveData) {
      if (active) stop()
      return
    }
    if (active) return
    active = true
    video.src = src
    video.load()
  }
  const events = ['loadedmetadata', 'loadeddata', 'seeked', 'canplay']
  video.hidden = video.muted = video.playsInline = true
  video.preload = 'auto'
  for (const event of events) video.addEventListener(event, schedule)
  video.addEventListener('error', fail)
  motion.addEventListener('change', sync)
  sync()
  return {
    update(value) {
      if (!Number.isFinite(value)) return
      progress = Math.max(0, Math.min(1, value))
      schedule()
    },
    destroy() {
      motion.removeEventListener('change', sync)
      for (const event of events) video.removeEventListener(event, schedule)
      video.removeEventListener('error', fail)
      stop()
    }
  }
}
