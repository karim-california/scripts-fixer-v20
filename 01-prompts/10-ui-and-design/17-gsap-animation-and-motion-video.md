# Prompt 17: Add GSAP Animation Spec (`78-`) & Build Motion Video Pipeline (`06-motion-video/`)

> **Use:** Run this prompt to add GreenSock (GSAP) animation standards cleanly into `02-spec/07-design-system/` without breaking `00-universal-ai-contract.md`, and to author the full `02-spec/07-design-system/06-motion-video/` section grounded in the sibling reference repos.

---

## 1. Ground-Truth Reading Order (Read First)

1. `02-spec/07-design-system/00-universal-ai-contract.md` (Master Precedence — always wins on app UI conflicts).
2. `02-spec/07-design-system/74-skeletons-speed-and-motion-catalog.md` (existing motion catalog).
3. `02-spec/10-research/01-motion-gsap-video-vision-and-claude-mem-harvest.md` (harvest matrix & precedence laws).
4. `02-spec/07-design-system/06-motion-video/readme.md` (motion video section index).
5. Sibling read-only references:
   - `../gsap-skills/skills/{gsap-core,gsap-timeline,gsap-scrolltrigger,gsap-plugins,gsap-react,gsap-performance,gsap-utils,gsap-frameworks}/SKILL.md`
   - `../motion-skills/skills/{motion-art-direction,animation-principles,repo-launch-video,remotion-video,javascript-animation,chart-animation,lower-thirds}/SKILL.md`
   - `../claude-video-vision/skills/video-perception/SKILL.md`

---

## 2. Hard Boundaries & Conflict Rules

- **Zero deletions** in `02-spec/07-design-system/02-*` through `77-*` (additive only).
- **Precedence Split (Non-Negotiable):**
  - **App UI (`src/`, `cmdui`, dashboards, tables, forms):** `00-universal-ai-contract.md` wins (`300ms` CSS discrete transitions, `transform: none` on hover/active, zero `transition: all`, zero `.shine-sweep`, zero hover `scale`/`translateY`). GSAP is opt-in ONLY for non-hover choreography (entrance stagger, FLIP layout reorder, SVG draw/morph, drag physics, scroll storytelling).
  - **Motion Video & Showreel Decks (`02-spec/07-design-system/06-motion-video/`):** Full GSAP Timeline + all free plugins (`SplitText`, `MorphSVG`, `DrawSVG`, `MotionPath`, `ScrollTrigger`, `Flip`, `CustomEase`, `GSDevTools`) allowed — **paused and scrubbed deterministically by frame** (`tl.progress(frame / totalFrames)`).
- **Free Licensing Rule:** NEVER generate `.npmrc` tokens or Club GSAP paywall instructions (all plugins are free in `npm install gsap`).
- **Hygiene:** Pure UNIX LF (`\n`), repo-relative paths inside Markdown files, `<= 195` lines per spec file, `<= 300` lines per Go/TS file.

---

## 3. Deliverables to Author

1. **`02-spec/07-design-system/78-gsap-animation-timelines-and-scrolltrigger.md`:**
   - App-UI vs. Video/Deck mode matrix reconciling `00-universal-ai-contract.md`.
   - Core tween rules (`x`/`y`/`scale`/`rotation`/`autoAlpha`, zero `width`/`height`/`top`/`left`).
   - React lifecycle (`useGSAP({ scope: ref })`, `contextSafe`, `gsap.context()` + `ctx.revert()`, `gsap.matchMedia()` for `prefers-reduced-motion`).
   - Timelines (labels, position parameter, defaults, nesting), `ScrollTrigger.batch()`, `Flip`, `gsap.quickTo()`, and Remotion frame-scrub pattern.
   - Copy-paste recipes + binary Do/Don't gate checklist.
2. **Update `02-spec/07-design-system/readme.md`** (additive Phase 21 entry linking `78-`) and **`02-spec/07-design-system/00-universal-ai-contract.md`** (one-line GSAP row pointing to `78-`).
3. **Author `02-spec/07-design-system/06-motion-video/01..05-*.md`:**
   - `01-motion-language-and-direction.md`
   - `02-engine-selection-gsap-remotion-canvas.md`
   - `03-facts-grounding-and-storyboard-schema.md`
   - `04-perceptual-qc-and-render-gates.md`
   - `05-templates-and-aspect-ratios.md`
4. **Author Twin Skills** (`.agents/skills/` + `.cursor/skills/` in lockstep, valid YAML frontmatter):
   - `gsap-and-motion-video` (routing GSAP web choreography + Remotion/Canvas video + `claude-video-vision` QC).

---

## 4. Verification Gates

- Run `python 03-ai-scripts/53-skill-frontmatter-validator.py` (exit `0`).
- Run `python linter-scripts/check-spec-cross-links.py` (exit `0`).
- Run `python linter-scripts/check-spec-folder-refs.py` (exit `0`).
- Run `python linter-scripts/check-design-system.py --root src --include-go-ui` (exit `0`).
- Confirm zero `d:\` / `C:\` / `file:///` absolute paths in newly authored Markdown files.
