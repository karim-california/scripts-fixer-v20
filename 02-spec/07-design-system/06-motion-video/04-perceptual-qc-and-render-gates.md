# Perceptual QC & Automated Render Gates

> **Companion to:** [`readme.md`](readme.md). Grounded in `../claude-video-vision/skills/video-perception/SKILL.md` (`4a4f990`, `v1.4.0`, MIT) and `../motion-skills` `scripts/` probes.

---

## 1. Mandatory 4-Step QC Workflow (Perception Before Sign-Off)

1. **`video_info` (Metadata First):** Check duration, width x height, FPS, codec, pixel format, and audio stream presence (`ffprobe`). For YouTube URLs, fetch captions/subtitles via `yt-dlp` first before audio transcription fallback.
2. **`video_analyze` (Structural Filters — Mandatory for `> 30s`):** Run `ffmpeg` structural filters **before** extracting frames so sampling targets real transitions, freezes, blur, silence, and loudness peaks.
3. **`video_watch` (Adaptive Frame Sampling):** Short clips (`< 2 min`) use `fps: "auto"`; longer clips assign variable FPS per segment (`0.1–0.5` static, `1–3` around cuts or spoken callouts).
4. **`video_detail` (Binary-Search Drill-Down):** Narrow suspect `3–5s` windows using `view_sample: 3` (first / middle / last frame) backed by a session frame manifest cache so frames are never re-extracted twice.

---

## 2. `ffmpeg` Structural QC Filter Matrix

| Intent | `ffmpeg` Filter | Threshold / Pass Target |
| :--- | :--- | :--- |
| Hard cuts / transitions | `scdet=t=8` (`t=4` dissolves, `t=15` handheld) | Matches planned `storyboard.json` beats |
| Unintended black frames | `blackdetect=d=0.1:pix_th=0.10` | `0` unplanned black gaps |
| Frozen / stuck output | `freezedetect=n=0.003:d=0.8` | Only hook (`>= 1.2s`) & end card (`>= 1.5s`) |
| Blurry or soft frames | `blurdetect` | No blurred text during hold windows |
| Exposure clipping | `signalstats` | Zero washed-out text / crushed darks |
| Motion energy check | `siti` | Confirms spatial/temporal movement rhythm |
| Dead audio silence | `silencedetect=n=-45dB:d=0.5` | Matches intentional pauses only |
| Broadcast loudness | `ebur128` | Target `-14 LUFS` web / `-16 LUFS` mobile, peak `<= -1 dBTP` |

---

## 3. Contact-Sheet & Encode Probe Commands

**Probe MP4 streams (`H.264` + `yuv420p` + exact size/FPS):**
```bash
ffprobe -v error -select_streams v:0 \
  -show_entries stream=codec_name,pix_fmt,width,height,r_frame_rate,duration \
  -of json out/video.mp4
```

**Tile one still per beat into a contact sheet (`3x2` grid):**
```bash
ffmpeg -y -i out/video.mp4 -vf "fps=0.3,scale=640:-1,tile=3x2" out/contact-sheet.png
```

**Verify transparent lower-third alpha channel (`yuva420p`):**
```bash
ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,pix_fmt out/lower-third.webm
```

---

## 4. Binary Human / AI Sign-Off Gate

| Gate | Requirement |
| :--- | :--- |
| **Q1 — Fact Pass** | Every visible string on `contact-sheet.png` maps to a line in `video/facts.md`. |
| **Q2 — Slide Pass** | Zero centered title-over-empty-ground beats; zero bullet lists; stage fills `~80%` width. |
| **Q3 — Readability Pass** | Code, labels, and install command are legible at `50%` thumbnail scale with zero edge clipping. |
| **Q4 — Alpha Pass** | Lower-thirds decode with `yuva420p` (or ProRes `4444`), empty lead/tail frames, `6%` title-safe inset. |
| **Q5 — Audio & Sync Pass** | Loudness within target, zero clipped peaks, beat landings align within `+-2` frames. |
| **Q6 — Codec Pass** | `h264` + `yuv420p` + `+faststart` for MP4; README GIF `<= 5 MB` and `<= 960px` wide. |
