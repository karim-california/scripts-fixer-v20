# Facts Grounding & Storyboard Schema

> **Companion to:** [`readme.md`](readme.md). Grounded in `../motion-skills/skills/repo-launch-video/SKILL.md` (`eaa7341`, MIT).

---

## 1. Zero-Invention Law (`video/facts.md`)

**Nothing may appear on screen unless it is recorded in `video/facts.md` with its exact source file and line.**

Collect facts strictly in this order:
1. `README*` — tagline, first real command/code example, top 3 features, install line.
2. Package manifest (`go.mod`, `package.json`, `pyproject.toml`, `Cargo.toml`) — exact module/binary/install name.
3. `CHANGELOG*` or latest release notes (for release videos).
4. Existing `docs/`, `assets/`, or safe read-only command output (`--help`, `--version`).

**Required `video/facts.md` Format:**

```markdown
# Video Facts Provenance

- Binary name: `gitmap` (`cli/cmd/root.go:12`)
- Tagline: "Fast multi-repo git orchestration CLI" (`README.md:3`)
- Install / run line: `gitmap --version` (`source: live --version output`)
- Omitted claim: "10x faster" (not stated with benchmark in repo — excluded)
```

- **Never invent** star counts, downloads, speedups, or user counts.
- **Copy code verbatim** (trim long lines without rewording APIs or flags).
- **Label mocks honestly** as `source: illustrative mock` inside `facts.md`.

---

## 2. Spine Structures (Pick One, Max `3` Features)

| Spine | Use When | Beats |
| :--- | :--- | :--- |
| **Before -> After** | Replaces a painful manual workflow | Painful version collapses into tool -> 2–3 features -> install |
| **Watch It Work** | Command or visual output is the product | Type command -> real output arrives -> 1 variation -> install |
| **What's New** | Version or release announcement | Version tag -> 2–4 changes shown working -> upgrade command |

**Timing Budget (`20s` at `30fps` = `600` frames; scale proportionally for `15s` or `30s`):**
- Hook: `0.0–2.5s` (name + tagline inside first `2s`)
- Core action / before-after: `2.5–8.0s`
- Features (`<= 3`, ~`2.5s` each): `8.0–16.0s`
- End card (name, exact install line, repo URL ONLY): `16.0–20.0s`

---

## 3. Continuous-Stage & Typography Sizing Math

- **One continuous stage:** Carry panels across beats (morph text/crop/position) instead of hard-cutting to centered title slides.
- **One block per spot:** Never overlap two fading code panels at the same coordinates mid-transition.
- **Text budget:** At most **~6 words** beside code/output per beat. No corner step numbers (`01 / 05`), no checkmark bullet lists, no decorative progress bars.
- **Monospace font-size formula** (code box fills `~80%` of frame width; monospace glyph width `~0.6 em`):

```text
fontSize = min(maxCapPx, (0.8 * frameWidthPx) / (0.6 * longestLineChars))
```

| Frame Width | `longestLineChars` | Calculated `fontSize` | Verdict |
| :-: | :-: | :-: | :--- |
| `1920px` | `40` | `64px` | Crisp at `50%` scale |
| `1920px` | `70` | `36px` | Split or trim trailing flag |
| `1080px` (`9:16`) | `36` | `40px` | Safe for Reels/Shorts |

---

## 4. Machine-Readable Storyboard JSON Schema (`video/storyboard.json`)

```json
{
  "fps": 30,
  "width": 1920,
  "height": 1080,
  "bpm": 120,
  "preset": "corporate",
  "factsPath": "video/facts.md",
  "sections": [
    { "id": "hook", "startSec": 0.0, "endSec": 2.5, "holdSec": 1.2 },
    { "id": "demo", "startSec": 2.5, "endSec": 8.0, "holdSec": 0.4 },
    { "id": "features", "startSec": 8.0, "endSec": 16.0, "holdSec": 0.3 },
    { "id": "endcard", "startSec": 16.0, "endSec": 20.0, "holdSec": 1.5 }
  ],
  "shots": [
    {
      "id": "shot-01-hook",
      "sectionId": "hook",
      "hero": "tagline-terminal",
      "maxWords": 6,
      "longestLineChars": 38,
      "factRefs": ["README.md:3"]
    }
  ],
  "events": [
    { "atSec": 0.5, "kind": "type_command", "target": "tagline-terminal" },
    { "atSec": 2.5, "kind": "stage_morph", "target": "tagline-terminal" }
  ]
}
```
