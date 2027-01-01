# Harvest Study: Motion Skills, GSAP Skills, Video Vision & Claude-Mem

- **Status:** Research Complete (Option A Approved: `02-spec/07-design-system/06-motion-video/`)
- **Date:** 2026-12-26
- **Source:** Read-only sibling clones `../motion-skills` (`eaa7341`), `../gsap-skills` (`aed9cfd`), `../claude-video-vision` (`4a4f990`), and `../claude-mem` (`f84429d`)
- **Outcome:** Track A placed under `02-spec/07-design-system/06-motion-video/` + `78-gsap-animation-timelines-and-scrolltrigger.md`; Track B universal cross-AI `MEM` scoped as Spec `587`.
- **Local Reference Clones (Sibling Workspace Repos, Read-Only):**

| Repository | Local Sibling | Commit / Version | License | Primary Role in Synergy |
| :--- | :--- | :--- | :--- | :--- |
| `iart-ai/motion-skills` | `../motion-skills` | `eaa7341` | MIT | Motion direction, Remotion/Canvas/data/launch video production |
| `greensock/gsap-skills` | `../gsap-skills` | `aed9cfd` | MIT | Authoritative GSAP core, timeline, ScrollTrigger, React & plugins |
| `jordanrendric/claude-video-vision` | `../claude-video-vision` | `4a4f990` (`v1.4.0`) | MIT | Multimodal video QC perception MCP (`ffmpeg` + audio + binary-search drill) |
| `thedotmack/claude-mem` | `../claude-mem` | `f84429d` (`v17.20.8`, shallow `--depth 1`*) | Apache-2.0 | Persistent SQLite/FTS5 memory, hooks, ACT-R decay, IDF-veto dedup |

*\*Full `claude-mem` history exceeded `1.26 GB` while the workspace drive had `1.68 GB` free; shallow `--depth 1` clone preserved all `5,177` HEAD files cleanly.*

---

## 1. Per-Repository Harvest

### 1.1 `iart-ai/motion-skills` (`../motion-skills`)
- **10 Core Skills (`skills/`):** `explainer-video`, `repo-launch-video`, `chart-animation`, `animated-infographic`, `talking-head-b-roll`, `remotion-video`, `javascript-animation`, `lower-thirds`, `motion-art-direction`, `animation-principles`.
- **19 Specialized Pack Repos (56+ skills):** TikTok/Reels `9:16`, text-message stories, YouTube, e-commerce, ads, data animation, explainer, Vox maps, web animation, motion design, kinetic typography, freelance motion, WebGL/GLSL, Manim, generative illustration, JS canvas + soundtrack.
- **Local Studio (`packages/iart-local`):** `127.0.0.1` player + esbuild draft hot-reload, git-tagged `vN` video versions, click-on-frame spatial feedback, read-only `--context` repo ingestion, and **forced still-frame QC before save**.
- **Reusable Craft Laws:**
  - `motion-art-direction`: Lock one motion language (easing family, base timing unit, transition family, stagger rhythm, motion intensity, hold discipline) + tone matrix (`calm`/`kinetic` × `soft`/`sharp`).
  - `animation-principles`: 3 layers (Primary/Hero, Secondary/Support, Ambient/Texture), 1/3 Distance & Simultaneity rules, `40-80ms` stagger capped at `~700ms`.
  - `repo-launch-video`: `video/facts.md` fact provenance (zero invented numbers), single continuous stage (no slide decks), arithmetic monospace sizing `fontSize = 0.8 * frameWidth / (0.6 * longestLineChars)`.
  - `remotion-video` & `chart-animation`: Pure frame-driven determinism (`useCurrentFrame()`, zero wall-clock CSS/D3/GSAP timers during render).
  - `lower-thirds`: Transparent VP9 WebM alpha / ProRes 4444 `.mov`, title-safe `6%` inset, empty lead/tail frames.

### 1.2 `greensock/gsap-skills` (`../gsap-skills`)
- **8 Official Skills (`skills/`):** `gsap-core`, `gsap-timeline`, `gsap-scrolltrigger`, `gsap-plugins`, `gsap-utils`, `gsap-react`, `gsap-performance`, `gsap-frameworks`.
- **Key Fact:** Following Webflow's acquisition, **all GSAP plugins** (including `SplitText`, `MorphSVG`, `DrawSVG`, `Flip`, `Draggable`, `ScrollTrigger`, `MotionPath`, `CustomEase`, `GSDevTools`) are **100% free** via standard `npm install gsap` (no Club tokens or `.npmrc`).
- **Engineering Rules:**
  - Animate compositor transforms (`x`, `y`, `xPercent`, `yPercent`, `scale`, `rotation`, `autoAlpha`) — never `width`/`height`/`top`/`left`/`margin`.
  - Register plugins once at app root; in React use `useGSAP({ scope: ref })` + `contextSafe()` (or `gsap.context()` + `ctx.revert()`).
  - Use `gsap.quickTo()` for high-frequency pointer followers and `ScrollTrigger.batch()` for viewport reveals.
  - Honor `prefers-reduced-motion` via `gsap.matchMedia()`.
  - For deterministic video renders, scrub paused timelines with `tl.progress(frame / totalFrames)`.

### 1.3 `jordanrendric/claude-video-vision` (`../claude-video-vision`)
- **6 MCP Tools (`mcp-server/src/tools/`):** `video_info`, `video_analyze`, `video_watch`, `video_detail`, `video_configure`, `video_setup`.
- **Perception Pipeline (Perception, Not Interpretation):**
  1. `video_info` (metadata, duration, resolution, audio presence; `yt-dlp` caption-first for YouTube).
  2. `video_analyze` (`ffmpeg` filters: `scdet`, `blackdetect`, `silencedetect`, `freezedetect`, `siti` motion, `blurdetect`, `signalstats` exposure, `ebur128` loudness, + parallel chunked transcription).
  3. `video_watch` (adaptive variable-FPS segments + Whisper/Gemini/OpenAI transcription).
  4. `video_detail` (binary-search frame drill-down using `view_sample` + manifest session cache so frames are never re-extracted twice).

### 1.4 `thedotmack/claude-mem` (`../claude-mem`, `v17.20.8`)
- **Key Native Antigravity Integration (`docs/public/antigravity-cli/setup.mdx`):** Installs plugin at `~/.gemini/config/plugins/claude-mem/` with `plugin.json`, `hooks.json`, `mcp_config.json`, `rules/AGENTS.md`, `skills/mem-search/SKILL.md`, validated via `agy plugin validate ... --strict`.
- **Highest-Value Patterns Not Yet Fully Present in `gitmap`:**
  1. **ACT-R Reinforcement Decay (`src/services/reinforcement/strength.ts`):** Embedding-free power-law strength `age^-0.5` over a FIFO window of max `10` UTC confirmation days (`YYYY-MM-DD`, idempotent same-day membership check). Boosts verified decisions that keep getting confirmed instead of raw recency.
  2. **IDF-Veto Near-Duplicate Gate (`src/services/dedup/idfVeto.ts`):** Fellegi-Sunter blocking key — vetoes merging two observations whenever any rare token in their symmetric difference has `idf > thetaIdf` (prevents merging `rdlp-api` vs `rdlp-plugin`).
  3. **3-Step Progressive Disclosure MCP (`src/servers/mcp-server.ts`):** `search` (compact index, ~50–100 tokens/row) → `timeline` (chronological neighbors) → `get_observations` (full records only for chosen IDs).
  4. **Token-Budgeted Session Priming (`src/services/context/`):** `ContextBudget.ts` + `TokenCalculator.ts` + `RuleFileMatcher.ts` (match rules to touched files only).
  5. **Privacy `<private>` Stripper:** Strips `<private>...</private>` blocks prior to storage, FTS5 indexing, and sync.
  6. **Smart File Folding (`src/services/smart-file-read/`):** Outline/signature view + `unfoldSymbol` before full file reads.
  7. **Work-View / My Rules / Review Stack:** Surfaces items waiting on the human + rule candidates distilled from repeated workflows.

---

## 2. Overlap Matrix vs. Existing `gitmap` Packages

| Capability | Existing `gitmap` Package | Gap Harvested from `claude-mem` / Others |
| :--- | :--- | :--- |
| SQLite FTS5 indexing | `cli/searcher/fts5_repo.go`, `cli/cmdmd/cmdmd.go` | No observation/memory FTS5 virtual table in `agyinteldb` or `cursormemdb` |
| Conversation & turn intel | `cli/store/agyinteldb/`, `cli/cmdagyintel/` (`<=12k` digest) | Lacks 3-step MCP (`search` → `timeline` → `get`), ACT-R decay, IDF-veto dedup |
| Cross-tool chat memory | `cli/store/cursormemdb/`, `cli/promptdb/` | Lacks `<private>` tag stripping & per-rule file matcher |
| File/task heatmap | `cli/heatmap/` | Lacks auto hook ingestion (`SessionStart`/`PostToolUse`/`Stop` spooler) |
| Lifecycle hooks | `cli/cmdhooks/` (git hooks installer) | Lacks Antigravity plugin lifecycle hook adapter (`agy plugin`) |
| Video/media tools | `cli/cmdmedia/` (`yt-dlp` + `ffmpeg` check) | Lacks `video_info`/`video_analyze`/`video_watch`/`video_detail` QC MCP |

---

## 3. Closed-Loop Antigravity Synergy ("Work Like Clockwork")

1. **Remember (`gitmap` + `claude-mem` patterns):** SessionStart injects token-budgeted index + ACT-R-ranked decisions (including approved brand palettes, easing curves, and past render RCAs).
2. **Design & Build (`gsap-skills` + `motion-skills`):** `02-spec/07-design-system/78-gsap-*` governs interactive web timelines (respecting `00-universal-ai-contract.md` stillness in app UI); `02-spec/07-design-system/06-motion-video/` produces deterministic MP4/WebM/GIF films grounded in `video/facts.md`.
3. **Inspect & QC (`claude-video-vision` patterns):** `ffmpeg` structural pass (`scdet`/`freeze`/`blur`/`silence`) + adaptive frame sampling verifies zero text collisions, crisp transitions, and accurate facts before shipping.
4. **Reinforce & Distill:** Verified outcomes reinforce their memory row via ACT-R (`YYYY-MM-DD` date append), failed checks record into `errors.db` / `heatmap`, and IDF-veto prevents duplicate bloat.

---

## 4. GSAP vs. `00-universal-ai-contract.md` Precedence Rule

- **App UI (`src/`, `cmdui`, dashboards, tables, forms):** `02-spec/07-design-system/00-universal-ai-contract.md` **WINS** (`300ms` CSS transitions, `transform: none` on hover/active, zero `transition: all`, zero `.shine-sweep`). GSAP is opt-in only for non-hover choreography (entrance stagger, FLIP layout reorder, SVG draw/morph, drag physics, scroll storytelling) wrapped in `gsap.matchMedia()` for `prefers-reduced-motion`.
- **Motion Video & Showreel Decks (`02-spec/07-design-system/06-motion-video/`):** Full GSAP Timeline + plugins allowed; timelines must be **paused and frame-scrubbed** (`tl.progress(frame / totalFrames)`) under Remotion/canvas renders.
