# 82 — Inline Badge Alignment, Icon-Compact Viewport-Aware Menus, Resting HUD & Live Theme Builder

> **Additive Contract (`00-`, `48-`, `69-`, `80-`, `81-`):** Extends [`00-universal-ai-contract.md`](./00-universal-ai-contract.md), [`48-compact-buttons-border-radius-and-icon-grouping.md`](./48-compact-buttons-border-radius-and-icon-grouping.md), [`69-glossy-buttons-tables-modals-and-states.md`](./69-glossy-buttons-tables-modals-and-states.md), [`80-github-dark-hc-menu-hygiene-and-notification-ux.md`](./80-github-dark-hc-menu-hygiene-and-notification-ux.md), and [`81-obsidian-top-glow-capsule-alignment-and-menu-hygiene.md`](./81-obsidian-top-glow-capsule-alignment-and-menu-hygiene.md). Zero earlier non-conflicting rules are deleted. Written so even low-tier AI models execute every rule verbatim without guesswork.

---

## 1. Inline Micro-Badge Row Alignment Contract

Every chip, pill, icon trigger, and status badge sitting inside one horizontal metadata row (for example `InstanceCardAccountRow`: `[Mail] [Email...] [Drift] [Dup] [U] [A] [Color] [ULTRA]`) **MUST** obey one identical vertical metric contract so uppercase glyphs, icons, and borders sit on one exact horizontal axis.

| Property | Mandatory Exact Value | Notes |
| :--- | :--- | :--- |
| Row height | `h-5` (`20px`) | Every sibling chip, button, icon-only badge (`w-5 h-5`), and icon wrapper (`h-5 inline-flex items-center`) uses `h-5`. |
| Layout & centering | `inline-flex items-center` | Add `justify-center` on icon-only and short-label pills. |
| Line-height lock | `leading-none` | Required on **both** the outer pill/button element **and** every inner text `<span>` so uppercase words (`ULTRA`, `FREE`, `U`, `P`, `A`) do not ride above their sibling glyph. |
| Icon dimensions | `w-2.5 h-2.5 shrink-0` | All micro-badge icons (`Gem`, `Diamond`, `Circle`, `Lock`, `AlertTriangle`, `Star`, `Palette`, `Check`) and color swatch dots at `xs` & `sm` MUST match `w-2.5 h-2.5` (never mix `w-3 h-3` beside `w-2.5 h-2.5`). |
| Padding & gap | `px-1.5` & `gap-1` | Uniform horizontal padding (except `w-5 h-5` square icon-only badges) and `gap-1` between icon and label across both `xs` and `sm`. **Drop `py-0.5`** because `h-5` owns height. |
| Corner radius | `rounded-[4px]` | Identical across `xs` & `sm` siblings (never mix `rounded`, `rounded-[3px]`, and `rounded-md`). |
| Border box model | `border` on **every** variant | Variants without a visible outline (e.g., filled `PRO` gradient badge) **MUST** carry `border border-transparent` so rendered height matches bordered siblings pixel-for-pixel. |
| CSS scale transforms | **BANNED (`scale-90` prohibited)** | Never apply `scale-90 origin-right` or any transform to shrink a badge in `xs` mode — transforms shift baselines and blur `1px` borders. |

```text
Good: [Mail] [dev***@ex.com] [!] [Lock U] [Lock A] [● Palette] [Gem ULTRA]
      ^---- every box: h-5 (20px), leading-none outer+inner, rounded-[4px], border, w-2.5 h-2.5 icons ----^

Bad:  [Mail] [dev***@ex.com] [!] [Lock(w-3) U] [●(w-3) Palette] [ULTRA scale-90 riding high]
```

**Unassigned fallback:** When an email chip has no email (`Unassigned`), keep `inline-flex items-center h-5 leading-none` so empty rows preserve the same row height.

---

## 2. Icon-Compacted, Viewport-Aware Menus & Context Menus

Flat, unclipped vertical lists of 10–12+ buttons break scanning and clip off short desktop viewports.

### 2.1 Grouping & Icon Compaction

1. **Never render 10–12+ flat stacked menu items** when actions naturally group by purpose (e.g., primary lifecycle actions, quick utilities, danger actions, or target selectors).
2. **Group peer quick actions into horizontal icon strips** (`inline-flex items-center` with `divide-x` separators, `w-7 h-7` or `h-7 px-2` controls) where every icon carries both `aria-label` and a hover `<Tooltip>` explaining the action clearly.
3. **Move secondary or multi-option trees into concise dropdown submenus** with clear chevron indicators and edge-flipping placement (`right` -> `left` when near viewport right edge).

### 2.2 Viewport Clamping, Edge-Flipping & Scrolling

Every portaled menu, popover, and context menu MUST compute bounded coordinates from live `window.innerWidth` / `window.innerHeight` and safe top chrome offset (`safeTop`, never slamming onto `<nav>`):

```ts
const MARGIN = 12;
const availableBelow = window.innerHeight - rect.bottom - MARGIN;
const availableAbove = rect.top - safeTop - MARGIN;
const shouldOpenUp = availableBelow < estimatedHeight && availableAbove > availableBelow;
const maxHeight = Math.max(120, (shouldOpenUp ? availableAbove : availableBelow));
const rawTop = shouldOpenUp ? rect.top - Math.min(estimatedHeight, maxHeight) - 4 : rect.bottom + 4;
const clampedTop = Math.max(safeTop + 4, Math.min(rawTop, window.innerHeight - MARGIN - Math.min(estimatedHeight, maxHeight)));
```

- **Apply `maxHeight` with `overflow-y-auto`** (`scrollbar-gutter: stable`) on the menu panel so content scrolls internally instead of clipping off screen.
- **Horizontal flip:** Flip right-aligned menus left when `left + menuWidth > window.innerWidth - MARGIN`, and clamp `left >= MARGIN`.
- **Forbidden shortcut:** Never clamp popups with magic formulas like `window.innerHeight - 360`, which slam short menus directly onto `<nav>` headers on compact screens.

### 2.3 Dismissal & Drag Isolation

1. Dismiss on **capture-phase `mousedown`** (`document.addEventListener('mousedown', handler, true)`) when clicking outside trigger + menu refs, so handlers inside draggable/stopPropagation parents still close the menu reliably.
2. Dismiss on **`Escape`** (`keydown`), closing the innermost submenu/menu first and returning focus to the trigger.
3. **Never place unlayered `position: relative` or `overflow: hidden` rules** in global CSS targeting elements that use Tailwind v4 `@layer utilities` classes (`fixed`, `absolute`, `overflow-y-auto`). Unlayered CSS overrides `@layer utilities` unconditionally, breaking portals, sticky bars, and menu scrolling.
4. **Navbar drag suppression:** Whenever any dropdown or context menu is open, mark the open trigger/portal root with `data-dropdown-open="true"`. Header/navbar `startDragging()` handlers **MUST** bail out immediately when `document.querySelector('[data-dropdown-open="true"]')` is present (so clicking inside or dismissing a menu near `<nav>` never starts a window drag).

---

## 3. Resting Low-Opacity Capture HUD

Floating capture/debug HUDs sit above live work and must stay unobtrusive until needed:

| State / Element | Mandatory Contract |
| :--- | :--- |
| Resting position | Compact docked bottom-right widget (never blocking centered pagination or toolbars). |
| Idle opacity | `opacity-20` at rest with smooth `transition-opacity duration-300`. |
| Active opacity | `opacity-100` on `:hover`, `:focus-within`, or whenever `isSendOpen` is true. |
| Empty history state | **Zero** empty `"No captures yet"` slab — collapse history rows cleanly when capture count is `0`. |
| Upper-bar Send control | Disable `Send` while dispatching (`disabled={isSending}`) and render it with a distinct high-contrast accent color so send-in-flight status is unmistakable. |

---

## 4. Browser Theme & Padding Builder Contract

When building or launching the live browser-based Theme & Padding Builder:

1. **Live token scope:** Expose editable tokens for **both** colors (surfaces, text, hairlines, accent) **and** geometry (spacing, padding, radius, element height) updating live CSS custom properties in real time.
2. **Clickable element inspector:** Clicking any rendered UI element selects it, reveals its active token bindings, and allows inline override without editing source files first.
3. **Snapshot-diff one-shot prompt export:** Keep an immutable baseline snapshot (`before`) and current edited state (`after`); export a single copy-ready one-shot prompt containing **only** changed token diffs and target selectors.
4. **Dynamic local HTTP API port:** Discover and connect to the live local backend API port (default `19527` via runtime config/env). **Never** hardcode retired/stale ports (`8045` or `1420`) in launcher URLs, UI copy, or fetch helpers.
5. **Palette dropdown keyboard dismissal:** Every color/swatch palette dropdown inside the builder MUST dismiss on `Escape` and capture-phase outside `mousedown`.

---

## 5. Mistakes to Strictly Avoid

| # | Mistake | Concrete Failure | Required Contract |
| :--- | :--- | :--- | :--- |
| **1** | Applying `scale-90 origin-right` to `TierBadge` at `xs` | Shrank pill off-baseline and blurred `1px` borders next to full-size siblings. | Remove transforms; use exact `h-5 leading-none rounded-[4px]`. |
| **2** | Omitting `leading-none` on inner label `<span>` or omitting `border` on filled `PRO` pill | Uppercase `ULTRA` rode above its gem glyph; `PRO` rendered 2px shorter than `FREE`/`ULTRA`. | Set `leading-none` on outer + inner spans and `border border-transparent` on borderless variants. |
| **3** | Mixing `w-3 h-3` and `w-2.5 h-2.5` icons inside one badge row (`Lock`, `AlertTriangle`, `Palette`) | Visual weight wobble and uneven padding inside `h-5` boxes. | Lock every micro-badge icon (and swatch dot at `xs`/`sm`) to `w-2.5 h-2.5`. |
| **4** | Shipping 12-item flat unclipped vertical context menus | Clipped off bottom of desktop windows and forced excessive vertical reading. | Group actions into icon strips with `<Tooltip>` + concise edge-flipping submenus. |
| **5** | Clamping dropdowns with `window.innerHeight - 360` | Slammed short menus straight onto `<nav>` header chrome. | Clamp using live `rect`, `safeTop + 4`, edge-flipping, and `maxHeight` + `overflow-y-auto`. |
| **6** | Writing unlayered `position: relative` or `overflow: hidden` in global CSS | Beat Tailwind `@layer utilities` `fixed`/`absolute`/`overflow-y-auto`, trapping popovers and killing scrolling. | Place resets inside `@layer base`/`@layer components` or scope narrowly; never beat utility positioning. |
| **7** | Triggering navbar `startDragging()` while a dropdown is open | Clicking or dismissing a menu near the top bar accidentally dragged the OS window. | Check `document.querySelector('[data-dropdown-open="true"]')` and bail out of drag. |
| **8** | Leaving Capture HUD at `opacity-100` with an empty `"No captures yet"` slab | Cluttered the corner even when idle and distracted from primary content. | Dock bottom-right at `opacity-20` idle -> `opacity-100` on hover/focus-within/`isSendOpen`; collapse empty slab. |
| **9** | Hardcoding `8045` or `1420` in Theme Builder launcher URLs | Opened dead endpoints and failed live preview/token sync. | Resolve the active HTTP API port dynamically (default `19527`). |
| **10** | Leaving palette/context menus without capture-phase `mousedown` + `Escape` dismissal | Menus stayed stuck open inside `stopPropagation` parents or keyboard workflows. | Register capture-phase `mousedown` + `Escape` listeners with proper cleanup. |
