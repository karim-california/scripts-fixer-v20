# 81 — Obsidian Top-Glow Glossy Hover, Capsule Dividers, Right-Edge Alignment & Menu Hygiene

> **Additive & Superseding Addendum (`00-`, `69-`, `80-`):** Extends [`00-universal-ai-contract.md`](./00-universal-ai-contract.md), [`69-glossy-buttons-tables-modals-and-states.md`](./69-glossy-buttons-tables-modals-and-states.md), and [`80-github-dark-hc-menu-hygiene-and-notification-ux.md`](./80-github-dark-hc-menu-hygiene-and-notification-ux.md). Zero earlier non-conflicting rules are deleted. Specifically supersedes `80-` §1.1 flat `#0D1117`/`#161B22`/`#30363D` button/card overrides and `80-` §3.1.3 two-pill Notifications toolbar split.

---

## 1. Mistakes Made — Strictly Prohibited

Every row below records a real regression shipped in prior passes. Future AI agents **MUST NOT** repeat any item in this table.

| # | Mistake Shipped | Why It Broke UX | Mandatory Fix |
| :--- | :--- | :--- | :--- |
| **1** | Flattening cards/buttons to solid `#0D1117`/`#161B22`/`#30363D` mixed with `#0c0e14`, `#101218`, `zinc-950/60`, stripping `.agm-obsidian-card`, `.agm-btn-glossy`, `.agm-orch-top-light-surface`. | Destroyed specular top-hairline depth and produced mismatched dark patches. | Keep flat-rest obsidian buttons and `0.3s` top-glow hairline hover via obsidian CSS classes & tokens (§2). |
| **2** | Adding Tailwind `!border-0` (`border-width: 0px !important`) on buttons inside `divide-x` capsules (e.g., `Copy \| Send \| Details \| Delete`, `Push \| Pull \| Bug \| Copy \| Clear \| ≡`). | Silently overrode `divide-x`'s `border-left-width: 1px`, erasing every vertical split divider. | Use `!border-y-0 !border-r-0 first:!border-l-0` or explicit `border-l` separator tokens (§3.1). |
| **3** | Splitting Notifications toolbar actions into two mismatched pills: `[Push \| Pull \| Bug]` (`rounded-full`) + `gap-1.5` + `[Copy ▾ \| Clear \| ≡]` (`rounded-[3px]`, `#30363D`). | Fractured hierarchy and mixed capsule shapes/colors in one toolbar. | Merge all 6 controls into **ONE** contiguous capsule with uniform height, radius, and `divide-x` (§3.2). |
| **4** | Mixing text `Details` next to icon-only row actions, with misaligned right insets (`px-3`=12px header/toolbar/footer vs `p-2.5`=10px scroll box without `scrollbar-gutter: stable` vs 23px error row vs 32px feed row). | Created jagged stepped right edges and awkward row width bloat. | Iconify compact row actions and align every right edge on **ONE** vertical line with `scrollbar-gutter: stable` (§3.3). |
| **5** | Mixing 4 heights in Mega Menu header (`24px`, `34px`, `~26px`, `28px`), 7 Instances toolbar buttons missing `h-full` (`py-1`), `rounded-[4px]` inside `rounded-[6px]` capsules, `rounded-[3px]` vs `rounded-full` count pills, and `h-6` badge beside `h-7` capsules. | Wavy baselines, notched inner corners, and inconsistent visual rhythm. | Lock sibling row items to one exact height (`h-7` / `28px`, child buttons `h-full`), matching radius inheritance, and `rounded-full` counts (§4). |
| **6** | Shipping `NotificationErrorsFilterPopover` and `Copy` split menu with bare `useState(false)` and zero outside-click/`Escape` listeners. | Popovers stayed trapped open until the user clicked the exact toggle again. | Wire `pointerdown` outside-click + `keydown` `Escape` dismissal on EVERY custom popover/split menu (§5). |
| **7** | Leaking `Split-DB: notifications/category-*.db` and `(notification-rules.db)` in modal chrome; retaining `Clean`/`Cockpit` toggle, `Export AI Reproduction` (`Swarm V7 \| Copy`), `Safety Gates Status` (`Prompts \| IDEs \| Git Dirty`), duplicate `Installer` button, clipped `Win` → `W` bar, bloated One-Liners cards, and `"Loading..."` reopen flashes. | Exposed internal plumbing, wasted menu space, clipped labels, and caused flicker. | Remove internal DB filenames and clutter; compact `Search` + `≡` flush with `×`; `#N` prefix first on instance cards; prevent label clipping (§6). |
| **8** | Wrapping `#btn-window-drag-handle` inside `SegmentedActionCapsule` (`data-tauri-drag-region="false"`), placing `data-tauri-drag-region="false"` on the grip itself, and letting `<Tooltip>` swallow `onMouseDown` before `e.preventDefault()` + async `startDragging()`. | Broke native frameless window dragging completely. | Give drag grips native `data-tauri-drag-region` (never `="false"`), skip `e.preventDefault()`, and isolate them from Tooltip mousedown interception (§7). |

---

## 2. Obsidian Top-Glow Glossy Hover Restoration (Supersedes `80-` §1.1 Flat Override)

All dark cards, glossy buttons, and orchestration surfaces MUST preserve the flat-rest Obsidian luminous surface contract — **NEVER** overwrite them with flat solid `#0D1117`/`#161B22`/`#30363D` fills or mixed ad-hoc hexes (`#0c0e14`, `#101218`, `zinc-950/60`).

| Token / Class | Exact Value | State & Rule |
| :--- | :--- | :--- |
| `--obsidian-btn-bg` | `transparent` | Flat rest fill for `.agm-btn-glossy`. |
| `--obsidian-btn-border` | `rgba(255, 255, 255, 0.08)` | Quiet rest hairline border. |
| `--obsidian-btn-specular` | `none` | Zero rest shadow / zero rest glare. |
| `--obsidian-btn-bg-hover` | `linear-gradient(135deg, rgba(56, 189, 248, 0.18) 0%, rgba(30, 41, 59, 0.92) 52%, rgba(15, 23, 42, 0.98) 100%)` | Dark cyan/slate obsidian sweep on hover (`::before` opacity `0` → `1`). |
| `--obsidian-btn-border-hover` | `rgba(56, 189, 248, 0.36)` | Subtle cyan rim on hover. |
| `--obsidian-btn-specular-hover` | `inset 0 1px 0 rgba(255, 255, 255, 0.14), 0 4px 12px -4px rgba(2, 6, 23, 0.72)` | Top `1px` specular hairline glow + anchored shadow. |
| Transition curve | `0.3s cubic-bezier(0.22, 1, 0.36, 1)` | Explicit properties only (`opacity`, `background-color`, `border-color`, `box-shadow`, `color`, `background-position`). |
| Motion lock | `transform: none` | **ZERO** lift, scale, bounce, or `.shine-sweep`. Honor `prefers-reduced-motion`. |
| Required surface classes | `.agm-obsidian-card`, `.agm-btn-glossy`, `.agm-orch-top-light-surface` | Preserve top `1px` `::before` hairline (`height: 1px; top: 0`) revealing on hover (`opacity: 0.45` → `1` on cards; `0` → `1` on orch top-light surfaces). |

**Light-theme parity:** Keep light `.error-history-card .agm-btn-glossy` overrides (`rgba(224, 242, 254, 0.92)` → `rgba(241, 245, 249, 0.98)`, border `rgba(14, 165, 233, 0.35)`, top specular `inset 0 1px 0 rgba(255, 255, 255, 0.8)`).

---

## 3. Capsule Split Dividers, Unified Toolbar & Right-Edge Alignment

### 3.1 Mandatory Vertical Split Dividers (`divide-x`)

- Every grouped button capsule MUST render a visible `1px` vertical divider between every adjacent pair of buttons (e.g., `divide-x divide-white/[0.10]` on dark, `divide-slate-300/70` on light, or `--ui-pill-divider`).
- **Strictly prohibited:** placing `!border-0` (`border-width: 0px !important`) on child buttons inside a `divide-x` container — `!border-0` zeroes `border-left-width` and erases split lines.
- **Required button reset inside capsules:** `!border-y-0 !border-r-0 first:!border-l-0` (or explicit `border-l border-[var(--ui-pill-divider)]` on siblings `> 0`) paired with `h-full rounded-none first:rounded-l-[inherit] last:rounded-r-[inherit]`.

### 3.2 One Unified Right-Aligned Notifications Action Capsule (Supersedes `80-` §3.1.3)

- Merge `[Push | Pull | Bug | Copy ▾ | Clear | ≡]` into **ONE** contiguous `h-7` capsule with one shared border, one outer radius, and `divide-x` separators between all 6 actions (including between `Copy` and its `▾` trigger when split).
- Zero `gap-1.5` split between sync and utility groups; zero mixed `rounded-full` beside `rounded-[3px]`.

### 3.3 Iconified Row Actions & One Right-Edge Alignment Line

- Compact row action capsules (`Copy | Send | Details | Delete`) MUST use **icon-only buttons** with `aria-label` and hover `Tooltip` — NEVER mix a text label (`Details`) beside icon-only siblings.
- Header controls, flush toolbar capsule, scroll-container cards (both Error rows and Feed rows), scrollbar track, and footer controls MUST share **one identical right-edge X coordinate**.
- Set `scrollbar-gutter: stable` on scroll containers and match horizontal padding across header, toolbar, scroll body, and footer (`px-3` = `12px` everywhere; ban `p-2.5` mismatching `px-3`).

```text
+-----------------------------------------------------------------------+
| [ Notifications ]  [ Errors (12) ]                                [×] |  <- right edge |
+-----------------------------------------------------------------------+                |
| [ Search... ] [Filter•]             [Push|Pull|Bug|Copy|▾|Clear|≡]    |  <- right edge |
+-----------------------------------------------------------------------+                |
| [▌ Error summary...                 ] [Copy|Send|Info|Del]           ||  <- scrollbar  |
| [▌ Feed item summary...             ] [Copy|Send|Info|Del]           ||     gutter     |
+-----------------------------------------------------------------------+     stable     |
| 12 items                                                   [ Settings ]  <- right edge |
+-----------------------------------------------------------------------+
  ^ px-3 (12px) uniform on header, toolbar, scroll viewport, footer
```

---

## 4. Uniform Row Height, Radius Inheritance & Count Pills

Every sibling control inside a single header bar or toolbar row MUST lock to one horizontal baseline and identical height:

1. **Exact row height:** Standard compact row height is `h-7` (`28px`). Sibling capsules, standalone buttons, search inputs, filter triggers, dropdowns, and status badges (`ManualCalmBadge`, toggle pills) MUST all match `h-7` (`28px`) — never mix `24px` (`h-6`), `26px`, `28px`, and `34px` in the same header/toolbar.
2. **Inner capsule buttons:** Every button inside an `h-7` capsule MUST set `h-full` (never rely on `py-1` content height).
3. **Outer-to-inner radius inheritance:** Inside a `rounded-[6px]` (or `rounded-full`) capsule, inner buttons use `rounded-none` (or inherit end caps) — NEVER mix `rounded-[4px]` inside `rounded-[6px]` capsules or mismatched outer radii in one row.
4. **Count badges:** Every numeric count badge inside headers, tabs, filter triggers, and toolbars MUST use `rounded-full` pill geometry — never mix `rounded-[3px]` square counts beside `rounded-full` pills.

---

## 5. Popover & Split-Menu Dismissal Contract

Every custom dropdown, filter popover (including `NotificationErrorsFilterPopover`), and split chevron menu (including the `Copy ▾` menu) MUST implement complete keyboard and pointer dismissal:

1. Attach a `document.addEventListener('pointerdown', ...)` listener while open; close if `event.target` is outside both the trigger ref and popover panel ref.
2. Attach a `document.addEventListener('keydown', ...)` listener while open; close on `event.key === 'Escape'` and return focus to the trigger.
3. Clean up both listeners in the `useEffect` return function. Bare `useState(false)` toggles without dismissal listeners are **banned**.

---

## 6. Clean Copy, Removed Clutter & `#N` Instance Labels

1. **Zero internal DB filenames in user chrome:** Never render `Split-DB: notifications/category-*.db`, `(notification-rules.db)`, or raw `.db` paths inside modal headers, subtitles, badges, or footers. Use concise plain-English copy.
2. **Removed menu clutter (DO NOT re-introduce):**
   - Do NOT re-add `Clean` / `Cockpit` mode toggles, `Export AI Reproduction` (`Swarm V7 | Copy`), `Safety Gates Status` (`Prompts | IDEs | Git Dirty`), duplicate `Installer` buttons, or bloated multi-line One-Liners cards.
   - Cache last-loaded menu data in state/store so reopening a menu NEVER flashes `"Loading..."` over previously loaded items.
3. **Compact header trailing slot:** Place right-aligned compact `Search` + Hamburger (`≡`) trigger flush with the close button (`×`), all locked to `h-7`.
4. **Instance sequence prefix FIRST:** On merged/grouped instance cards and selectors, always display `#N` first (`#1 default`, `#2 2-1868`, `#3 ...`) with a rich hover `Tooltip` (never hide `#N` behind trailing badges or truncate away the number).
5. **No clipped segmented labels:** Dense segmented bars (e.g., OS switcher `Win | Mac | Linux`) MUST set `w-full` on the container and `whitespace-nowrap min-w-0` with sufficient horizontal padding on segments so `Win` never clips to `W`.

```text
+-----------------------------------------------------------------------+
| AGM   [ Search...                  ] [ ≡ ]   [×]                      |  <- all h-7, flush
+-----------------------------------------------------------------------+
| #1 default            | #2 2-1868            | [ Win | Mac | Linux ]  |  <- #N first, no clip
+-----------------------------------------------------------------------+
```

---

## 7. Window Drag Handle Native Tauri Region Rule

Native frameless window dragging breaks if a drag grip loses its Tauri drag-region attribute or has mousedown intercepted.

| Element | Required Attribute | Mousedown & Tooltip Rule |
| :--- | :--- | :--- |
| Drag grip (`#btn-window-drag-handle`) | `data-tauri-drag-region` (boolean/present; **NEVER** `="false"`) | Mount **OUTSIDE** `SegmentedActionCapsule` (which sets `data-tauri-drag-region="false"`). Do **NOT** call `e.preventDefault()` on `onMouseDown`, do **NOT** route dragging through async `startDragging()`, and do **NOT** wrap the grip in a `<Tooltip>` that intercepts `onMouseDown`. |
| Window click buttons (`Min`, `Max`, `Close`) | `data-tauri-drag-region="false"` | Stay inside their own contiguous segmented pill capsule so clicks remain 100% responsive and never initiate a window drag. |

```text
+-------------------------------------------------------------+
| [ :: ]   Title / Brand               [ _ | □ | × ]          |
|   ^                                    ^                    |
|   data-tauri-drag-region               SegmentedActionCapsule
|   OUTSIDE capsule, NO Tooltip mousedown (data-tauri-drag-region="false")
+-------------------------------------------------------------+
```

---

## 8. Low-Tier AI Pre-Ship Audit Checklist

Verify every single box before reporting any UI task done:

- [ ] **1.** Obsidian top-glow restored: `.agm-obsidian-card`, `.agm-btn-glossy`, and `.agm-orch-top-light-surface` intact with `--obsidian-btn-bg: transparent`, `0.3s cubic-bezier(0.22, 1, 0.36, 1)` hover reveal, zero transform lift/scale, and zero flat `#0D1117`/`#161B22`/`#30363D` overrides?
- [ ] **2.** Every `divide-x` grouped button capsule shows crisp `1px` vertical dividers between EVERY adjacent button with **zero** `!border-0` on children?
- [ ] **3.** Notifications toolbar actions merged into **ONE** contiguous right-aligned capsule `[Push | Pull | Bug | Copy | ▾ | Clear | ≡]` (zero 2-pill split, zero `gap-1.5` break)?
- [ ] **4.** Compact row actions (`Copy`, `Send`, `Details`/`Info`, `Delete`) are icon-only with tooltips and `aria-label` (zero mixed text `Details` button)?
- [ ] **5.** Header, toolbar, scroll viewport (`scrollbar-gutter: stable`), Error rows, Feed rows, and footer right edges align on **ONE** vertical line (`px-3` = `12px`)?
- [ ] **6.** Every sibling control in each header/toolbar row shares exact height (`h-7` = `28px`, capsule buttons `h-full`), matching radius inheritance, and `rounded-full` count pills?
- [ ] **7.** Every custom popover and split chevron menu dismisses on BOTH outside `pointerdown` click and `Escape` key with listener cleanup?
- [ ] **8.** Zero internal `.db` filenames (`Split-DB: ...`, `notification-rules.db`) appear in user-facing modal/menu chrome, and zero removed clutter (`Clean`/`Cockpit`, `Swarm V7 | Copy`, `Safety Gates Status`, duplicate `Installer`, `"Loading..."` flash) returned?
- [ ] **9.** Merged/grouped instance labels lead with `#N` (`#1 default`, `#2 2-1868`), right-aligned `Search` + `≡` sit flush with `×`, and dense segmented controls never clip (`Win` stays `Win`)?
- [ ] **10.** `#btn-window-drag-handle` sits **outside** `SegmentedActionCapsule`, carries native `data-tauri-drag-region` (never `="false"`), skips `e.preventDefault()`, and avoids Tooltip mousedown interception?
