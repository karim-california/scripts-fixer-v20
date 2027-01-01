# Motion Language & Creative Direction

> **Companion to:** [`readme.md`](readme.md) and [`../78-gsap-animation-timelines-and-scrolltrigger.md`](../78-gsap-animation-timelines-and-scrolltrigger.md). Grounded in `../motion-skills/skills/motion-art-direction/SKILL.md` (`eaa7341`, MIT).

---

## 1. The One Rule

**Lock the motion-language table before animating a single frame.** Every shot obeys one easing family, one base timing unit, one transition family, one stagger rhythm, one intensity budget, and one hold floor. Consistency reads as confidence; mixing styles reads as noise.

---

## 2. Direction Workflow (`7` Decisions)

| Step | Decision | Output Artifact |
| :-: | :--- | :--- |
| 1 | **Brief** | Audience, one message, platform, duration, 3 mood adjectives |
| 2 | **Tone & Energy** | Single cell in the `calm`/`kinetic` x `soft`/`sharp` matrix |
| 3 | **Motion Language** | Completed 6-row spec table (Section 4) |
| 4 | **Hierarchy** | Elements ranked into Primary / Secondary / Ambient |
| 5 | **Restraint Pass** | Explicit list of static anchors that never animate |
| 6 | **Shot Direction** | Intent per beat (not raw keyframes yet) |
| 7 | **Consistency Audit** | Pass/fail check against the spec table before render |

---

## 3. Tone Matrix & Named Presets

Pick **one** preset per video and reuse it across every shot:

| Preset | Tone Cell | Duration | Signature Easing | Overshoot | Best For |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Premium** | Calm-Soft | `350–600ms` | `cubic-bezier(0.4, 0, 0.2, 1)` | `0%` | Editorial, architecture, luxury |
| **Corporate** *(Default)* | Calm-Sharp | `200–400ms` | `cubic-bezier(0.2, 0, 0, 1)` | `0–3%` | Developer tools, CLI demos, fintech |
| **Playful** | Kinetic-Soft | `150–300ms` | `cubic-bezier(0.34, 1.56, 0.64, 1)` | `10–20%` | Tutorials, lifestyle, onboarding |
| **Energetic** | Kinetic-Sharp | `100–250ms` | `ease-out-expo` | `15–30%` | Launch teasers, beat-synced reels |

---

## 4. Motion-Language Spec Table (Fill Once Per Project)

| Property | Rule | Default Example (`Corporate` / `Calm-Sharp`) |
| :--- | :--- | :--- |
| **Easing Family** | Max 2 curves (`in` exit + `out` landing) | `cubic-bezier(0.22, 1, 0.36, 1)` landing, `power2.in` exit |
| **Base Timing Unit** | Atomic duration; scale others as multiples | `0.4s` (`0.2s` micro, `0.4s` enter, `0.8s` major stage move) |
| **Transition Family** | Single transition grammar across beats | Match-cut + shared-element move + crossfade (no wipes/spins) |
| **Stagger Rhythm** | Delay between grouped items | `40–80ms` cascade, capped at `~700ms` total |
| **Motion Intensity** | Distance / scale / overshoot cap | Travel `<= 24px`, scale `0.96 -> 1.0`, overshoot `<= 2%` |
| **Hold Discipline** | Minimum rest between beats | Hook `>= 1.2s`, end card `>= 1.5s`, mid-beats `>= 0.3s` |

---

## 5. Three Motion Layers & Restraint Laws

1. **Primary (Hero):** The single thing the beat is about — slowest, clearest easing; lands on the audio beat.
2. **Secondary (Support):** Labels, arrows, cursors, subtle shifts — smaller, faster, exits cleanly so it never competes.
3. **Ambient (Texture):** Faint grain or ultra-slow drift — low contrast, zero hard cuts.

**Hard Restraint Laws:**
- Exactly **one hero per frame**; if two elements fight for attention, demote one.
- Follow the **1/3 Distance & Simultaneity** rules: avoid moving every layer across the full frame simultaneously.
- Never loop-animate body text while the viewer is reading it.
- Never transition the transition (no wipe + spin + fade stacked).
- **One "wow" moment per video** — a second cancels the first.
- Reuse project tokens from [`../tokens/universal-tokens.css`](../tokens/universal-tokens.css) (`--ds-bg`, `--ds-surface`, `--ds-brand`, `--ds-text`) unless the target repo supplies its own palette.
