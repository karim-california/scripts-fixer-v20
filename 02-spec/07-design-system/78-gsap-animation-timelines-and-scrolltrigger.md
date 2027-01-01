# GSAP Animation, Timelines & ScrollTrigger (`Plan 587` Track A)

> **Additive Tier-2 Card (`<= 195` lines):** Companion to [`00-universal-ai-contract.md`](00-universal-ai-contract.md), [`74-skeletons-speed-and-motion-catalog.md`](74-skeletons-speed-and-motion-catalog.md), and [`06-motion-video/readme.md`](06-motion-video/readme.md). Grounded in `../gsap-skills` (`aed9cfd`, MIT). Zero deletions in `02-*` through `77-*`.

---

## 1. Master Precedence Matrix (App UI vs. Choreography vs. Video)

| Surface | Governing Rule | Allowed GSAP Scope | Strictly Banned |
| :--- | :--- | :--- | :--- |
| **App UI** (`src/`, `cmdui`, tables, forms, cards, nav) | [`00-universal-ai-contract.md`](00-universal-ai-contract.md) **WINS** | Opt-in non-hover choreography ONLY: initial entrance stagger (`<= 8` rows), `Flip` layout reorder, SVG `DrawSVG`/`MorphSVG` stateful icons, active pointer `Draggable` | Hover `scale`/`translateY`, `transition: all`, `.shine-sweep`, ambient bouncing, button press `scale(0.95)`, layout thrash |
| **Marketing / Storytelling / Decks** (scroll narratives, hero demos) | `78-` + `prefers-reduced-motion` | Full `gsap.timeline()`, `ScrollTrigger` (`scrub`/`pin`/`batch`), `SplitText`, `Flip`, `MotionPath`, `CustomEase` | Unscoped selectors, missing cleanup, `markers: true` in production |
| **Motion Video & Showreels** ([`06-motion-video/`](06-motion-video/readme.md)) | Pure function of `frame` | All free GSAP plugins — **paused and scrubbed deterministically** via `tl.progress(frame / totalFrames)` | Wall-clock timers, unseeded `Math.random()`, live `requestAnimationFrame` loops during render |

---

## 2. Licensing & Installation (100% Free — Zero Club Tokens)

Following Webflow's acquisition, **all GSAP plugins** are free via standard npm:

```bash
npm install gsap
npm install @gsap/react   # when using React
```

Free plugin set includes: `ScrollTrigger`, `Flip`, `Draggable`, `SplitText`, `MorphSVGPlugin`, `DrawSVGPlugin`, `MotionPathPlugin`, `CustomEase`, and `GSDevTools`. **NEVER** generate `.npmrc` auth tokens or paid Club GSAP instructions.

---

## 3. Core Tween & Compositor Rules

- **Animate compositor properties ONLY:** `x`, `y`, `z`, `xPercent`, `yPercent`, `scale`, `scaleX`, `scaleY`, `rotation`, `rotationX`, `rotationY`, `skewX`, `skewY`, and `autoAlpha` (preferred over `opacity` — sets `visibility: hidden` at `0` so invisible overlays stop blocking clicks).
- **Never animate layout properties:** `width`, `height`, `top`, `left`, `right`, `bottom`, `margin`, or `padding`.
- **Use camelCase keys** in vars (`backgroundColor`, `transformOrigin`), and `svgOrigin: "cx cy"` for shared-center SVG rotations.
- **Avoid double-start overwrites:** when stacking multiple `.from()` or `.fromTo()` tweens on the same target property, set `immediateRender: false` on later tweens.
- **Directional rotation:** suffix `"_short"`, `"_cw"`, or `"_ccw"` (e.g., `rotation: "-170_short"`).
- **Clean up inline styles:** use `clearProps: "visibility"` or `clearProps: "all"` when CSS classes must reclaim control after completion.
- **Eases:** reuse at most two curves per piece (e.g., `"power3.out"` or `CustomEase.create("ds-out", ".4,0,.2,1")`, plus one exit curve `"power2.in"`).

```ts
gsap.fromTo(
  ".hero-line",
  { autoAlpha: 0, y: 16 },
  { autoAlpha: 1, y: 0, duration: 0.4, stagger: 0.06, ease: "power3.out" }
);
```

---

## 4. React Lifecycle & Reduced Motion (Mandatory)

- **Always register plugins once** at app root (`gsap.registerPlugin(useGSAP, ScrollTrigger)`).
- **Always use `useGSAP({ scope: containerRef })`** instead of bare `useEffect`. If `useEffect` is unavoidable, wrap inside `gsap.context(() => { ... }, containerRef)` and return `() => ctx.revert()`.
- **Wrap post-mount event handlers** (`click`, `pointerenter`, `pointerdown`) with `contextSafe()` so dynamically created tweens revert cleanly on unmount and remove DOM listeners in cleanup.
- **Never execute `gsap.*` or `ScrollTrigger.*` during SSR** — run strictly inside client hooks.
- **Always guard motion with `gsap.matchMedia()`:**

```tsx
useGSAP(
  (_context, contextSafe) => {
    const mm = gsap.matchMedia();
    mm.add(
      {
        isMotionAllowed: "(prefers-reduced-motion: no-preference)",
        isReducedMotion: "(prefers-reduced-motion: reduce)",
      },
      (ctx) => {
        const { isReducedMotion } = ctx.conditions ?? {};
        if (isReducedMotion) {
          gsap.set(".reveal-row", { autoAlpha: 1, y: 0 });
          return;
        }
        gsap.from(".reveal-row", { autoAlpha: 0, y: 12, duration: 0.3, stagger: 0.06 });
      }
    );
    const onToggle = contextSafe(() => gsap.to(".drawer", { autoAlpha: 1, duration: 0.3 }));
    buttonRef.current?.addEventListener("click", onToggle);
    return () => {
      buttonRef.current?.removeEventListener("click", onToggle);
      mm.revert();
    };
  },
  { scope: containerRef }
);
```

---

## 5. Timelines, ScrollTrigger & High-Frequency Input

- **Timelines (`gsap.timeline`):** define shared `defaults: { duration: 0.3, ease: "power3.out" }`, add named labels (`tl.addLabel("beat-intro")`), and place children via relative position params (`"<"`, `"-=0.15"`, `"+=0.3"`).
- **`ScrollTrigger.batch()`:** prefer over spawning dozens of independent triggers for card/list viewport reveals; omit `trigger`, `scrub`, `snap`, and `toggleActions` inside `batch()` vars.
- **Pinning rule:** when `pin: true`, never animate the pinned wrapper itself — animate its children. Use `clamp(top bottom)` / `clamp(bottom top)` to keep triggers inside scroll bounds, and call `ScrollTrigger.refresh()` after dynamic layout shifts.
- **Pointer tracking:** use `gsap.quickTo(el, "x", { duration: 0.2, ease: "power3.out" })` instead of creating a new `gsap.to()` on every `pointermove`.
- **Layout transitions:** use `Flip.getState(targets)` → mutate DOM/state → `Flip.from(state, { duration: 0.3, ease: "power2.inOut", absolute: true })`.

```ts
ScrollTrigger.batch(".motion-card", {
  interval: 0.1,
  batchMax: 4,
  start: "top 85%",
  onEnter: (batch) =>
    gsap.to(batch, { autoAlpha: 1, y: 0, duration: 0.3, stagger: 0.06, overwrite: "auto" }),
});
```

---

## 6. Deterministic Frame-Scrub Pattern (Video Renders)

For [`06-motion-video/`](06-motion-video/readme.md) (Remotion, headless Playwright frame capture, or Canvas export):

```ts
const tl = gsap.timeline({ paused: true });
tl.to(".stage-card", { x: 240, autoAlpha: 1, duration: 1.2, ease: "power3.out" });

// Called per rendered frame — zero wall-clock drift, repeatable PNG output
export function seekFrame(frame: number, totalFrames: number): void {
  const progress = Math.min(1, Math.max(0, frame / Math.max(1, totalFrames)));
  tl.progress(progress);
}
```

---

## 7. Binary Do / Don't Acceptance Gate

| Gate | Requirement |
| :--- | :--- |
| **G1 — Precedence** | App UI hovers remain `transform: none` with `300ms` CSS discrete transitions (`00-universal-ai-contract.md`). |
| **G2 — Compositor** | Zero `width`/`height`/`top`/`left`/`margin`/`padding` tweens; `autoAlpha` replaces bare `opacity` fades. |
| **G3 — Scope & Cleanup** | Every React animation runs in `useGSAP({ scope })` or `gsap.context()` + `ctx.revert()`, with `contextSafe()` on late handlers. |
| **G4 — Reduced Motion** | `gsap.matchMedia()` settles elements directly to final state under `prefers-reduced-motion: reduce`. |
| **G5 — Zero Club Tokens** | Zero `.npmrc` auth lines or Club paywall references. |
| **G6 — Prod Hygiene** | Zero `markers: true` left in ScrollTrigger configs; zero SSR calls to `gsap.*`. |
| **G7 — Render Determinism** | Video timelines declare `{ paused: true }` and advance solely via `.progress(frame / totalFrames)`. |
