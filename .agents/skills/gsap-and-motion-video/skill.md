---
name: gsap-and-motion-video
description: >-
  Route interactive GSAP animations, scroll storytelling, Remotion/Canvas motion
  videos, transparent lower-thirds, and ffmpeg perceptual video QC using
  02-spec/07-design-system/78-gsap-animation-timelines-and-scrolltrigger.md and
  02-spec/07-design-system/06-motion-video/.
---

# GSAP Animation & Motion Video

Use this skill whenever building GSAP web choreography, scroll-triggered sections, launch/explainer videos, transparent lower-thirds, or perceptual video QC checks.

## 1. Authoritative Spec Reading Order

1. `02-spec/07-design-system/00-universal-ai-contract.md` — always wins on App UI conflicts.
2. `02-spec/07-design-system/78-gsap-animation-timelines-and-scrolltrigger.md` — GSAP core, React lifecycle, ScrollTrigger, free plugins, and frame-scrubbing.
3. `02-spec/07-design-system/06-motion-video/readme.md` — motion video section index (`01`–`05`).
4. Load only the matching sub-doc:
   - Direction & tone: `02-spec/07-design-system/06-motion-video/01-motion-language-and-direction.md`
   - Engine choice: `02-spec/07-design-system/06-motion-video/02-engine-selection-gsap-remotion-canvas.md`
   - Facts & storyboard: `02-spec/07-design-system/06-motion-video/03-facts-grounding-and-storyboard-schema.md`
   - Perceptual QC: `02-spec/07-design-system/06-motion-video/04-perceptual-qc-and-render-gates.md`
   - Aspect templates: `02-spec/07-design-system/06-motion-video/05-templates-and-aspect-ratios.md`

## 2. Hard Rules

- **App UI Stillness Wins:** On `src/`, `cmdui`, dashboards, tables, and forms, keep `300ms` CSS discrete transitions and `transform: none` on hover/active. Restrict GSAP in app UI to non-hover choreography (initial entrance stagger `<= 8` rows, `Flip` reorder, SVG morph/draw toggles, active pointer drag).
- **100% Free GSAP Plugins Only:** Never emit `.npmrc` auth lines or Club GSAP paywall instructions.
- **Compositor Properties Only:** Animate `x`, `y`, `xPercent`, `yPercent`, `scale`, `rotation`, and `autoAlpha`. Never animate `width`, `height`, `top`, `left`, `margin`, or `padding`.
- **React Safety:** Use `useGSAP({ scope: ref })` + `contextSafe()` (or `gsap.context()` + `ctx.revert()`). Wrap motion with `gsap.matchMedia()` for `prefers-reduced-motion: reduce`. Never run `gsap.*` during SSR.
- **Fact Provenance First:** Write `video/facts.md` before designing any launch/release video. Never invent numbers, flags, or benchmarks.
- **Pure Frame Determinism:** Advance video renders strictly by `frame` (`useCurrentFrame()` or paused `tl.progress(frame / totalFrames)`). Zero `Math.random()`, `Date.now()`, or wall-clock CSS transitions during render.
- **QC Before Delivery:** Run `ffprobe` + `ffmpeg` structural filters (`scdet`, `blackdetect`, `freezedetect`, `blurdetect`, `signalstats`, `silencedetect`, `ebur128`) and inspect a contact sheet before delivering MP4/WebM/GIF outputs.

## 3. Sibling Read-Only References

When deeper plugin or craft detail is needed, read (never modify) `../gsap-skills`, `../motion-skills`, and `../claude-video-vision`.
