# Aspect-Ratio Templates & Lower-Third Contracts

> **Companion to:** [`readme.md`](readme.md) and [`01-motion-language-and-direction.md`](01-motion-language-and-direction.md). Grounded in `../motion-skills/skills/{repo-launch-video,explainer-video,lower-thirds}/SKILL.md`.

---

## 1. Standard Delivery Formats

| Template | Resolution | FPS | Safe Margin | Duration | Max GIF / Bitrate |
| :--- | :-: | :-: | :-: | :-: | :--- |
| **Launch / Explainer (`16:9`)** | `1920 x 1080` | `30` | `6%` (`115px` X / `65px` Y) | `15–30s` | MP4 `crf 18`; GIF `960px`, `12fps`, `< 5 MB` |
| **Reels / Shorts / TikTok (`9:16`)** | `1080 x 1920` | `30` | `10%` top, `18%` bottom (platform UI), `6%` sides | `15–45s` | MP4 `crf 20`, H.264 `yuv420p` |
| **Feed / Square (`1:1`)** | `1080 x 1080` | `30` | `8%` all sides (`86px`) | `10–25s` | MP4 `crf 20`, optional loop |
| **Lower-Third Overlay (Alpha)** | `1920 x 1080` | `30` | `6%` title-safe inset (bottom-left anchor) | `4–6s` | `VP9 .webm` (`yuva420p`) or `ProRes 4444 .mov` |

---

## 2. Lower-Third Alpha Overlay Rules

1. **Empty lead & tail frames:** First `2` frames and last `2` frames MUST be `100%` transparent (`alpha = 0`) so NLE editors never see a single popped pixel.
2. **Hold budget:** Enter `0.35s` → hold `3.0–4.5s` → exit `0.3s` (no bouncing/pulsing while speaker talks).
3. **Typography:** Use `Ubuntu` / `Poppins` + `JetBrains Mono` from [`../tokens/universal-tokens.css`](../tokens/universal-tokens.css); high-contrast backing plate (`>= 4.5:1` WCAG AA) so text reads over bright footage.
4. **No clutter:** Name + role (max 2 lines) only.

---

## 3. `16:9` Launch Film Beat Sheet (`20s` Default)

| Window | Beat | Motion Layer Focus |
| :--- | :--- | :--- |
| `0.0–2.5s` | **Hook** | Name + tagline inside first `2s`; `>= 1.2s` hold once settled |
| `2.5–8.0s` | **Core Demo** | Command typed / before-state collapses into live output |
| `8.0–16.0s` | **3 Features** | Stage morphs in place across `3` concrete actions (`~2.5s` each) |
| `16.0–20.0s` | **End Card** | Name, exact install command, repo URL (`>= 1.5s` hold) |

---

## 4. `9:16` Vertical Adaptation Rules

- **Reflow, never center-crop `16:9`:** Rebuild terminal lines to `<= 36` chars (`fontSize >= 40px`).
- **Keep critical text inside vertical safe box:** Avoid the bottom `18%` (captions/controls) and right `12%` (action buttons).
- **Hook frame `0`:** Start visually populated at frame `0` (no slow fade from empty black) so feed autoplay thumbnails convert immediately.
- **Captioned silence:** Assume muted autoplay — every spoken point needs crisp synced text labels (`<= 6` words per beat).

---

## 5. Theme Alignment With GitMap Design System

- **Obsidian Dark:** `--ds-bg: #080A0F`, `--ds-surface: #0B0E14`, `--ds-text: #F4F6FA`, `--ds-brand: #22C55E` (`#052E16` ink).
- **Crisp Light (often sharper for code/docs films):** `--ds-bg: #F4F8F5`, `--ds-surface: #FFFFFF`, `--ds-text: #0F172A`, `--ds-brand: #15803D` (`#FFFFFF` ink).
- **Never** default to dark-navy neon-purple glows.
