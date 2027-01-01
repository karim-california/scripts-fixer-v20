# 06 — Motion Video Engineering Specification

- **Status:** Active Standard (Track A Complete)
- **Research Grounding:** [01-motion-gsap-video-vision-and-claude-mem-harvest.md](../../10-research/01-motion-gsap-video-vision-and-claude-mem-harvest.md)
- **Companion Design System Cards:** [`00-universal-ai-contract.md`](../00-universal-ai-contract.md) | [`78-gsap-animation-timelines-and-scrolltrigger.md`](../78-gsap-animation-timelines-and-scrolltrigger.md)
- **Authoring Prompt:** [17-gsap-animation-and-motion-video.md](../../../01-prompts/10-ui-and-design/17-gsap-animation-and-motion-video.md)
- **Twin Skill:** `gsap-and-motion-video` (`.agents/skills/` + `.cursor/skills/`)

## 1. Purpose

Defines the deterministic, code-driven motion video pipeline inside the reusable `01–20` design-system band (`02-spec/07-design-system/06-motion-video/`) — unifying **`iart-ai/motion-skills`** direction/production, **`greensock/gsap-skills`** timeline choreography, and **`jordanrendric/claude-video-vision`** automated perceptual QC.

## 2. Section Documents (`01`–`05`)

| Seq | File | Scope |
| :-: | :--- | :--- |
| `01` | [01-motion-language-and-direction.md](01-motion-language-and-direction.md) | Tone matrix (`calm`/`kinetic` x `soft`/`sharp`), 3 layers (Primary/Secondary/Ambient), 1/3 rules, named presets |
| `02` | [02-engine-selection-gsap-remotion-canvas.md](02-engine-selection-gsap-remotion-canvas.md) | When to pick GSAP timeline-scrub, Remotion React MP4, zero-asset HTML Canvas, or alpha lower-thirds |
| `03` | [03-facts-grounding-and-storyboard-schema.md](03-facts-grounding-and-storyboard-schema.md) | `video/facts.md` zero-invention rule, `BPM`/`SECTIONS`/`SHOTS`/`EVENTS` JSON contract, monospace sizing math |
| `04` | [04-perceptual-qc-and-render-gates.md](04-perceptual-qc-and-render-gates.md) | `ffmpeg` `scdet`/`freeze`/`blur`/`silence`/`ebur128` analysis, contact sheets, alpha decode checks, `probe-mp4` |
| `05` | [05-templates-and-aspect-ratios.md](05-templates-and-aspect-ratios.md) | `16:9` launch/explainer, `9:16` Reels/Shorts, `1:1` square, transparent WebM/ProRes 4444 lower-thirds |

## 3. Non-Negotiable Production Laws

1. **Fact Provenance First:** Every on-screen claim, metric, flag, or command must exist in `video/facts.md` with source file and line. Zero invented numbers.
2. **Pure Function of Frame:** Compute every visual property from `frame` / `t` (`useCurrentFrame()` or paused `tl.progress(frame / totalFrames)`). Zero `Math.random()`, `Date.now()`, or wall-clock CSS transitions during video renders.
3. **One Continuous Stage:** Carry visual elements across beats instead of building slide decks of centered titles and bullet lists.
4. **No Generated Slop:** No dark-navy neon-glow defaults, no fake credits, no corner step numbers (`01 / 05`), max ~6 words per beat beside the action.
5. **QC Before Delivery:** Extract contact sheets + run `ffmpeg` structural filters (`scdet`, `freezedetect`, `blurdetect`, `silencedetect`, `ebur128`) and verify text collisions, readability at 50% scale, and audio sync before handing off outputs.

## 4. Reference Sibling Clones (Read-Only)

- `../motion-skills` (`skills/` + `packages/iart-local`)
- `../gsap-skills` (`skills/gsap-*`)
- `../claude-video-vision` (`mcp-server/src/` + `skills/video-perception`)
- `../claude-mem` (`src/services/{context,dedup,reinforcement,sqlite,top-of-mind}`)
