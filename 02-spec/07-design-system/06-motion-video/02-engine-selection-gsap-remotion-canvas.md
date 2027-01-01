# Engine Selection: GSAP Scrub, Remotion, Canvas & Alpha Overlays

> **Companion to:** [`readme.md`](readme.md) and [`../78-gsap-animation-timelines-and-scrolltrigger.md`](../78-gsap-animation-timelines-and-scrolltrigger.md). Grounded in `../motion-skills/skills/{remotion-video,javascript-animation,chart-animation,lower-thirds}/SKILL.md`.

---

## 1. Decision Matrix (Pick One Primary Renderer)

| Deliverable | Recommended Engine | Why | Output Format |
| :--- | :--- | :--- | :--- |
| **Repo Launch / Release Film (`15–30s`)** | **Remotion** (React + `useCurrentFrame()`) | Declarative scenes, typed props, deterministic MP4 + README GIF | `out/launch.mp4` + `out/launch.gif` |
| **Complex SVG Morph / Kinetic Type / Choreography** | **GSAP Timeline (`paused: true`) + Playwright frame capture** | Full free plugin suite (`SplitText`, `MorphSVG`, `DrawSVG`, `MotionPath`, `CustomEase`) scrubbed frame-by-frame | `PNG` sequence → `ffmpeg` MP4 |
| **Procedural Particles / Audio-Reactive / Zero-Asset Loop** | **HTML5 Canvas (`t = frame / fps`)** | Zero DOM churn, pure math functions of time, fast headless export | `MP4` / `WebM` |
| **Transparent Stream / Editor Lower-Thirds** | **HTML/GSAP or Remotion w/ alpha channel** | Crisp DOM typography with true alpha transparency, `6%` title-safe inset | `VP9 .webm` (alpha) or `ProRes 4444 .mov` |
| **Interactive In-Browser Preview / Product Story** | **GSAP + `ScrollTrigger`** ([`../78-`](../78-gsap-animation-timelines-and-scrolltrigger.md)) | Live user control with `useGSAP` + `matchMedia()` | Live React DOM |

---

## 2. Universal Determinism Contract (Zero Drift)

Every offline video render MUST satisfy all 5 rules:

1. **Frame-indexed state:** Derive transforms, opacity, counters, charts, and type reveals solely from `frame` and `fps` (`t = frame / fps`).
2. **Zero wall-clock timers:** Ban `setTimeout`, `setInterval`, `Date.now()`, `performance.now()`, live CSS `transition`, and D3 `.transition()` during offline capture.
3. **Seeded randomness only:** If grain or particles use jitter, seed a deterministic PRNG from `(seed, index)` — never bare `Math.random()`.
4. **Paused GSAP timelines:** Always construct `gsap.timeline({ paused: true })` and call `tl.progress(frame / totalFrames)` on each capture tick.
5. **Wait for assets before frame `0`:** Await `document.fonts.ready` and image decode before grabbing the first frame so no fallback font flashes mid-intro.

---

## 3. Minimal Frame-Capture Encoding Recipes

**MP4 (`H.264`, universal playback, `yuv420p`):**
```bash
ffmpeg -y -framerate 30 -i frames/f-%05d.png \
  -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart out/video.mp4
```

**README GIF (`960px` wide, `12fps`, `< 5 MB`):**
```bash
ffmpeg -y -i out/video.mp4 \
  -vf "fps=12,scale=960:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse" \
  out/video.gif
```

**Transparent Lower-Third (`VP9` alpha `.webm`):**
```bash
ffmpeg -y -framerate 30 -i frames/lt-%05d.png \
  -c:v libvpx-vp9 -pix_fmt yuva420p -b:v 2M out/lower-third.webm
```

**Local Draft Studio Pattern (from `../motion-skills/packages/iart-local`):**
- Keep draft server bound to `127.0.0.1` only.
- Ingest target repository strictly read-only (`--context`).
- Tag milestones cleanly (`v1`, `v2`, ...) and force a contact-sheet still-frame inspection before saving final outputs.
