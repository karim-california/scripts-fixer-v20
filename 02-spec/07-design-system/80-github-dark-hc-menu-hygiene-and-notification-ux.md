# 80 — GitHub Dark HC Palette, Menu Hygiene, Single-Line Controls & Notification Center UX

> **Additive Contract (`46-`, `64-`, `71-`, `79-`):** This specification extends [`00-universal-ai-contract.md`](./00-universal-ai-contract.md), [`46-contrast-play-notification-and-instance-bars.md`](./46-contrast-play-notification-and-instance-bars.md), [`64-universal-ui-polish-mindmap-and-bug-recorder.md`](./64-universal-ui-polish-mindmap-and-bug-recorder.md), [`71-bug-recorder-media-truth-gate.md`](./71-bug-recorder-media-truth-gate.md), and [`79-flat-upload-logger-inline-edit-and-recorder-hud-ux.md`](./79-flat-upload-logger-inline-edit-and-recorder-hud-ux.md) additively. Zero earlier rules are deleted or weakened. Every constraint below is written as a mechanical rule so low-tier AI models can apply and verify it without guessing.

> [!WARNING] Partially superseded by [`81-obsidian-top-glow-capsule-alignment-and-menu-hygiene.md`](./81-obsidian-top-glow-capsule-alignment-and-menu-hygiene.md)
> Flat `#0D1117`/`#161B22`/`#30363D` button/card overrides (§1.1) and the 2-pill Notifications toolbar split (`[Push | Pull | Bug]` + `[Copy v | Clear | Menu]`, §3.1.3) are superseded by `81-` (Obsidian top-glow glossy hover restoration, unified single action capsule, `!border-0`/`divide-x` fix, right-edge alignment, uniform row heights, popover dismissal, DB-filename hiding, and native Tauri drag region rules). All non-conflicting rules below remain active.

---

## 1. Approved Palette & Hover Tokens (`GitHub Dark HC` + Kanban + Instance Cards)

Dark engineering menus, mega menus, top-level navigation chrome, Kanban boards, and instance cards MUST share one crisp neutral dark surface palette. Leftover Royal Violet borders (`#40285e`) are **banned** as default chrome.

### 1.1 Canonical Token Table

| Role | Token / Exact Hex | Usage Rule |
| :--- | :--- | :--- |
| **Canvas (deepest background)** | `#0D1117` | Main viewport canvas, top-level mega menu shell background. |
| **Surface (primary panel / card)** | `#161B22` | Cards, mega menu columns, popovers, instance card planes. |
| **Elevated / Hover surface** | `#21262D` | Hover background for rows/menu items, inset controls, secondary buttons. |
| **Primary accent (interactive / focus)** | `#58A6FF` | Active tab indicator, focused input ring, primary links, selected filter indicator. |
| **Accent hover / solid CTA** | `#388BFD` | Solid primary button hover state (`transform: none`). |
| **Primary text (high contrast)** | `#F0F6FC` | Headings, primary labels, active menu text (`> 15:1` on `#0D1117`). |
| **Warning / attention accent** | `#F5BF58` | Pending/stale/rate-limited warning pills and icons (never neon yellow fills behind white text). |
| **Active left stripe** | `#FACC15` (`3px` solid left border) | Active/selected row or highlighted instance card stripe (`border-l-[3px] border-l-[#FACC15]`). |
| **Kanban obsidian card class** | `.agm-kanban-card-obsidian` | Required surface class for dark Kanban task cards so hairlines, hover plane shifts, and left-stripe alignment stay consistent. |
| **CSS Override Hygiene** | Zero `!important` | Palette override sheets (e.g., `05-palette-overrides.css`) MUST NOT rely on `!important`. |
| **Banned legacy chrome** | `#40285e` (Royal Violet) | **NEVER** use `#40285e` on top-level menu borders, mega menu frames, or default dividers. |

---

## 2. Prohibited Menu Anti-Patterns & Single-Line Sleep Mode RCA

Dense navigation menus degrade quickly when AI models stack redundant labels, shout in ALL-CAPS, leak internal codenames, or cram padding.

### 2.1 DO / DON'T Contract

| Area | DON'T (Banned) | DO (Required) |
| :--- | :--- | :--- |
| **Sleep Mode Row** | Render 3 redundant parts across stacked lines: `"Sleep Mode"` label + `"OFF"` badge + `"Timer: Off \| 2h \| 4h \| 8h"`. | Collapse to **ONE line**: `[Moon Icon] [Off \| 2h \| 4h \| 8h]`. The selected segment (`Off`) already communicates state. |
| **Section Headings** | Use ALL-CAPS headers (`DEPLOY`, `CAPTURE`, `TEAM`, `SAFETY GATES STATUS`). | Use **Title Case** (`Deploy`, `Capture`, `Team`, `Safety Gates Status`). |
| **Dev Jargon & Codenames** | Ship internal/legacy jargon in user menus (`Hover DOM`, `Letterly V6`, `Queue Pause`, `Kiwi Boss`). | Replace with concise, task-oriented plain English (`Start Capture`, `Snap Screen`, `Grab Clipboard`). |
| **Spacing & Density** | Cram columns/controls flush against borders with tiny `px-1 py-0.5` padding. | Give balanced breathing room (`px-3 py-2.5` section padding, clear column gutters, single-line aligned controls). |
| **Verbose App Titles** | Render clipped strings like `AGM (Antigravity Ma...`. | Shorten cleanly to `AGM` (full product name belongs only in About/tooltips). |
| **Search Bar Companion** | Strand Search alone with no quick access to the full navigation index. | Place a compact **Full Menu** dropdown trigger directly beside Search. |
| **Toolbar Toggle Labels** | Repeat obvious switch names inline (e.g., `"Auto-Switch"` text crowding dense toolbars). | When context is unambiguous, render a compact toggle switch with `aria-label` and a rich explanatory hover `Tooltip`. |

### 2.2 Canonical Mega Menu & 1-Line Sleep Mode Wireframe

```text
+------------------------------------------------------------------------------+
| [ Search...                     ] [ Menu v ]     [ #3 v | >> ] [ C|B|U|≡ ]   |
+------------------------------------------------------------------------------+
| Capture             | Deploy              | Team             | Shutdown      |
| - Start Capture     | - Current Build     | - Active Nodes   | Safety Gates  |
| - Snap Screen       | - Fleet Sync        | - Shared Queues  | [ OK ] [ OK ] |
| - Grab Clipboard    | - Release Audit     | - Roles          | [Moon][Off|2h|4h|8h]
+---------------------+---------------------+------------------+---------------+
| AGM  ·  All systems nominal                                  [ Settings ]    |
+------------------------------------------------------------------------------+
```

---

## 3. Notification Center & Errors Toolbar Contract

Notification/error modals are diagnostic workbenches. Double wrappers and nested scrollbars waste vertical space and hide the filter state.

### 3.1 Structural Rules

1. **Flush Toolbar Outside Scroll Container:** Mount the errors toolbar **outside** the scrollable list (`feedScrollRef`), flush directly beneath the tab bar (`border-b border-white/[0.08] px-3 py-2 bg-[#0B0E14]`). **BAN** wrapping the toolbar inside an extra bordered card or secondary scrolling container.
2. **Left Controls (`Search + Filter`):** Place the Search input on the left with an adjacent **Filter icon button** opening a compact severity/source filter popover (show a subtle dot or count badge when a filter is active).
3. **Right Controls (Two Contiguous Segmented Capsules):**
   - Sync cluster: `[Push | Pull | Bug]`
   - Utility cluster: `[Copy v | Clear | Menu]`
4. **Mandatory Active-Filter Tooltips:** Every toolbar button MUST carry a hover `Tooltip` clearly stating whether the action respects the current active filter (e.g., `"Push filtered errors (12)"`, `"Clear visible errors"`).
5. **Split `Copy` Dropdown:** Clicking the primary `Copy` button copies the current filtered set. Opening the split chevron exposes:
   - `Copy All (Filtered)`
   - `Copy Only Errors`
   - `Copy Only Warnings`
6. **Real Sync Callbacks:** Wire `Pull` to a real state refresh callback — **NEVER** leave placeholder no-op stubs (`() => undefined`).

### 3.2 Canonical Toolbar Wireframe

```text
+------------------------------------------------------------------------------+
| [ Notifications ]  [ Errors (12) ]                                     [ x ] |
+------------------------------------------------------------------------------+
| [ Search errors... ] [Filter•]         [Push|Pull|Bug]  [Copy v|Clear|Menu]  | <- Flush outside scroll
+------------------------------------------------------------------------------+
|▌ Error   ...                                                                 | <- Single feedScrollRef
|▌ Warning ...                                                                 |
+------------------------------------------------------------------------------+
```

---

## 4. Portal Z-Index Layer Hierarchy (`PORTAL_Z`)

Every floating menu, popover, context menu, tooltip, and modal MUST consume the centralized `PORTAL_Z` map. Arbitrary inline z-index literals (`z-[90]`, `z-[100]`, `z-[9990]`, `z-[9998]`, `z-[9999]`, `z-[10000]`) are **banned** because they slip underneath floating capture HUD overlays (`z-[90000]`).

| Layer Key | Class | Numeric Value | Permitted Use |
| :--- | :--- | :--- | :--- |
| Capture HUD (reference floor) | `z-[90000]` | `90000` | Floating screenshot/recorder HUD bars (below interactive menus). |
| `PORTAL_Z.dropdown` | `z-[100400]` | `100400` | Context menus, `More` popovers, compact nav capture menus. |
| `PORTAL_Z.megaMenu` | `z-[100500]` | `100500` | Top-level mega menu panel. |
| `PORTAL_Z.tooltip` | `z-[100600]` | `100600` | Non-modal hover tooltips. |
| `PORTAL_Z.modal` | `z-[100700]` | `100700` | Lightboxes, settings/auth/notifications modals. |
| `PORTAL_Z.modalTooltip` | `z-[100800]` | `100800` | Tooltips rendered inside open modals. |
| `PORTAL_Z.toast` | `z-[250000]` | `250000` | Non-blocking toast notifications (respecting `16px` obstacle clearance per `79-`). |

---

## 5. Cat MY-Aligned Auth Forms & White Floating Capture Pill

1. **Ban Native Browser Validation Bubbles:** Login, backup password, and settings forms MUST add `noValidate` on `<form>` and remove native HTML `required` / `isRequired` attributes so browser bubbles (`"Please fill out this field."`) **never** appear.
2. **Inline Field Errors:** Render validation failures inline beneath each field via `errorText` + `aria-invalid="true"`. Use crisp `rounded-[6px]`, `h-11` inputs and flat primary CTAs (`transform: none`).
3. **Profile Popover Card:** Mirror Cat MY session-pill anatomy: `ShieldCheck` icon, username, muted email, Title Case role chip (zero underscores), divider, and crisp `Sign Out` button.
4. **White Minimized Capture Pill (Refinement for Floating Minimized State):** When the capture bar collapses to a minimized pill over dark workspaces, use clean white Cat MY pill tokens (`rounded-full border border-slate-200/80 bg-white px-2.5 py-1 text-slate-900 shadow-xl`). **Never** hide the drag grip, pulse dot, timer, frame count, quick `Snap`, or `Expand` icons behind hover-only `opacity-0` rules — every control MUST remain immediately discoverable.

---

## 6. Low-Tier AI Self-Audit Checklist

Verify every gate mechanically before marking a UI task complete:

- [ ] **1.** Do dark mega menus, top-level menus, and cards use `GitHub Dark HC` tokens (`#0D1117`, `#161B22`, `#58A6FF`, `#F0F6FC`, `#21262D`, `#388BFD`, `#F5BF58`, `#FACC15` `3px` left stripe) with **zero** `#40285e` Royal Violet defaults?
- [ ] **2.** Do dark Kanban task cards apply `.agm-kanban-card-obsidian`, and does `05-palette-overrides.css` contain **zero** `!important` declarations?
- [ ] **3.** Does the Sleep Mode control render on **ONE single line** (`[Icon] [Off | 2h | 4h | 8h]`) with zero redundant `"Sleep Mode"` label and zero duplicate `"OFF"` badge?
- [ ] **4.** Are **zero** ALL-CAPS section headers present in mega menus/dropdowns (Title Case only)?
- [ ] **5.** Are **zero** dev jargon/codename labels (`Hover DOM`, `Letterly V6`, `Queue Pause`, `Kiwi Boss`) visible in menus or buttons?
- [ ] **6.** Are truncated app titles shortened cleanly (`AGM`, never `AGM (Antigravity Ma...`), and is a full menu dropdown placed beside Search?
- [ ] **7.** Is the Notifications / Errors toolbar hoisted **outside** `feedScrollRef` with flush `border-b` styling, zero double wrapper, and zero nested scrollbar?
- [ ] **8.** Does the Errors toolbar show `Filter` beside Search, right-aligned `[Push | Pull | Bug]` + `[Copy v | Clear | Menu]`, active-filter tooltips on every button, and split `Copy` (`Copy All (Filtered)`, `Copy Only Errors`, `Copy Only Warnings`)?
- [ ] **9.** Do all context menus, more popovers, and capture menus use `PORTAL_Z.dropdown` (`z-[100400]`) with zero hardcoded `z-[90]`/`z-[100]`/`z-[9990]`/`z-[9998]`/`z-[9999]`/`z-[10000]`?
- [ ] **10.** Do auth and backup-password forms set `noValidate`, omit native `required`, and render inline `errorText` + `aria-invalid` instead of browser `"Please fill out this field."` bubbles?
- [ ] **11.** Does the profile popover render `ShieldCheck`, username, email, Title Case role chip, and `Sign Out` matching Cat MY session-pill anatomy?
- [ ] **12.** Does the minimized white capture pill use `bg-white text-slate-900 shadow-xl` with grip handle, pulse dot, timer, frame count, `Snap`, and `Expand` **always visible** (zero `opacity-0` hover hiding), plus `data-toast-obstacle`, `data-recorder-ui="true"`, and `data-audit-ignore="true"`?
