# 83 — Session/Track Two-State Hover Glow & Compact Icon+Tooltip Action Bars

> **Additive Contract (`00-`, `47-`, `53-`, `69-`, `80-`, `81-`, `82-`):** Extends [`00-universal-ai-contract.md`](./00-universal-ai-contract.md), [`47-css3-03s-motion-waterdrop-and-glow-restraint.md`](./47-css3-03s-motion-waterdrop-and-glow-restraint.md), [`53-hover-progress-and-design-logger.md`](./53-hover-progress-and-design-logger.md), [`69-glossy-buttons-tables-modals-and-states.md`](./69-glossy-buttons-tables-modals-and-states.md), [`80-github-dark-hc-menu-hygiene-and-notification-ux.md`](./80-github-dark-hc-menu-hygiene-and-notification-ux.md), [`81-obsidian-top-glow-capsule-alignment-and-menu-hygiene.md`](./81-obsidian-top-glow-capsule-alignment-and-menu-hygiene.md), and [`82-inline-badge-alignment-icon-compact-menus-and-live-builder.md`](./82-inline-badge-alignment-icon-compact-menus-and-live-builder.md). Zero earlier rules are deleted.

## 1. Scope

Codifies the exact two-state dark Obsidian Session `#22` / Track button hover-glow contract and compact single-row icon+tooltip action bar geometry across `gitmap`, `inspect-page`, and `bug-reporting-api`.

## 2. Canonical Two-State Surface & Hover Glow Contract

| State | Surface / Fill | Border & Top Hairline | Shadow / Glow | Motion |
| :--- | :--- | :--- | :--- | :--- |
| **Rest** | `linear-gradient(180deg, #181e29 0%, #0e131b 100%)` (via `--ds-*` tokens) | `1px solid rgba(255, 255, 255, 0.11)`; top `1px` `::before` hairline `opacity: 0.18..0.32` | `none` or single quiet hairline inset (`<= 0.08` alpha) | Idle |
| **Hover** | Dark accent-tinted Obsidian wash (`rgba(56, 189, 248, 0.12)` to `rgba(15, 23, 42, 0.98)`) | Accent hairline rim `<= 20%` alpha; top `1px` `::before` hairline `opacity: 1` | Subtle rim glow `<= 20%` alpha + anchored dark drop shadow | `300ms cubic-bezier(0.22, 1, 0.36, 1)`, `transform: none` |
| **Focus-visible** | Same dark plane | `2px solid var(--ds-accent)` with `outline-offset: 2px` | None beyond focus ring | Immediate |
| **Active / Pressed** | Recessed dark surface | Accent border `0.38` alpha | Inset dark press shadow `<= 0.35` | `150ms` |
| **Disabled** | Rest dark surface at `opacity: 0.45..0.55` | Rest hairline | `none` | `cursor: not-allowed`, zero hover glow |
| **Loading** | Same height/width (zero CLS) | Rest or subtle accent rim | Inline `14px` spinner replacing icon | `prefers-reduced-motion` static ring |

## 3. Strictly Forbidden Anti-Patterns

1. **White-on-White Outer Hover Bleed:** **BANNED** — never paint `::before` strips using `--ds-white` at `42%`/`62%` opacity `0.92`, `24%` white insets, or 4 stacked neon/white shadows.
2. **Inverted Light-Fill Hover Flash:** **BANNED** — never invert dark Obsidian buttons to bright light/chalky backgrounds on hover.
3. **Transform Lift / Scale / Bounce:** **BANNED** — `transform: none` on hover/active/focus; never animate layout padding, height, or width.
4. **Bulky Multi-Line Publish / Action Bars:** **BANNED** — never wrap `11+` verbose text buttons across 2–3 rows inside tight headers or toolbars (e.g., duplicate `MD`/`NDJSON`/`View`/`Present` pills).

## 4. Compact Single-Row Icon+Tooltip Action Bar Contract

- **Geometry:** Lock sibling toolbar buttons to one uniform height (`h-6` `24px`, `h-7` `28px`, or `h-8` `32px`), `gap: 4px..6px`, single row (`flex-wrap: nowrap`), `scrollbar-gutter: stable` on scroll containers.
- **Icons & Labels:** Use crisp vector icons (`14px..16px`, `strokeWidth: 1.75`) with concise `aria-label` and hover `<Tooltip>` explanation; reserve text labels for one primary CTA (`Publish`) or compact split triggers (`Copy ▾`).
- **Grouping & Dividers:** Group related actions inside one `divide-x` capsule using `!border-y-0 !border-r-0 first:!border-l-0` (never `!border-0`, which erases split lines).
- **Tooltips:** Delay `180–250ms`, dark Obsidian surface (`>= 4.5:1` contrast), viewport-clamped placement, `Escape`-dismissible, zero pointer blocking (`pointer-events: none` on non-interactive tooltip bubble).
- **Overflow / Secondary Actions:** Collapse rarely used exports into a split chevron dropdown (`Copy ▾` -> Markdown, NDJSON, AI Prompt, CSS Tokens) with capture-phase outside `mousedown` + `Escape` dismissal.

## 5. Reference Token Snippet (CSS Custom Properties Only)

```css
.ds-action-btn {
  position: relative;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  min-height: 28px;
  color: var(--ds-text);
  background: var(--ds-surface-grad);
  border: 1px solid var(--ds-border-hairline);
  border-radius: var(--r-compact, 6px);
  transform: none;
  transition:
    background-color 300ms cubic-bezier(0.22, 1, 0.36, 1),
    border-color 300ms cubic-bezier(0.22, 1, 0.36, 1),
    box-shadow 300ms cubic-bezier(0.22, 1, 0.36, 1),
    color 300ms cubic-bezier(0.22, 1, 0.36, 1);
}

.ds-action-btn::before {
  content: "";
  position: absolute;
  inset: 0 1px auto 1px;
  height: 1px;
  background: var(--ds-specular-hairline);
  opacity: 0.24;
  pointer-events: none;
  transition: opacity 300ms cubic-bezier(0.22, 1, 0.36, 1);
}

.ds-action-btn:hover:not(:disabled) {
  border-color: var(--ds-accent-rim-20);
  box-shadow: 0 0 0 1px var(--ds-accent-rim-12), 0 4px 12px -4px var(--ds-shadow-deep);
  transform: none;
}

.ds-action-btn:hover:not(:disabled)::before {
  opacity: 1;
}

.ds-action-btn:focus-visible {
  outline: 2px solid var(--ds-accent);
  outline-offset: 2px;
}

@media (prefers-reduced-motion: reduce) {
  .ds-action-btn,
  .ds-action-btn::before {
    transition: none;
  }
}
```

## 6. Cross-Repo Adoption Matrix

| Repo | Surface / File | Required Adoption |
| :--- | :--- | :--- |
| `gitmap` | `cli/cmdui/` & `02-spec/07-design-system/` | Canonical SSOT propagated via `76-sync-shared-from-gitmap.py` (`SYNC_ROOTS`) |
| `inspect-page` | `37-pro-button-animations.css`, `44-plan69-polish.css`, `GuidePublishTray` | Remove white-on-white `::before` bleed; compact icon+tooltip Guide bar |
| `bug-reporting-api` | `resources/views/guides/`, `public/assets/css/`, `resources/js/` | Obsidian Dark `/g/{slug}` compact icon header, `>= 4.5:1` contrast, zero glow bleed |

## 7. Five-Point Playwright Visual Verification Checklist

- [ ] **Rest:** Clean dark Obsidian gradient (`#181e29 -> #0e131b`), hairline `0.18..0.32`, zero white haze.
- [ ] **Hover:** Crisp hairline `opacity: 1`, glow rim `<= 20%` alpha, `transform: none`, zero chalky washout.
- [ ] **Focus:** Clear `2px` `--ds-accent` focus ring with `outline-offset: 2px` on keyboard `Tab`.
- [ ] **Compact:** Single horizontal row of icon+tooltip buttons (zero wrapped 2-row publish walls, zero duplicate links).
- [ ] **Narrow (`390px`):** Zero horizontal overflow, split dropdown flips inside viewport bounds, `>= 4.5:1` contrast on every label/badge.
