# 84 — Anti-Overwrapping, Flat Alignment, Compact Capsules & UI Hygiene Observer

> **Additive Contract (`00-`, `47-`, `53-`, `69-`, `79-`, `80-`, `81-`, `82-`, `83-`):** Extends [`00-universal-ai-contract.md`](./00-universal-ai-contract.md), [`81-obsidian-top-glow-capsule-alignment-and-menu-hygiene.md`](./81-obsidian-top-glow-capsule-alignment-and-menu-hygiene.md), [`82-inline-badge-alignment-icon-compact-menus-and-live-builder.md`](./82-inline-badge-alignment-icon-compact-menus-and-live-builder.md), and [`83-session-track-two-state-hover-glow-and-compact-icon-bars.md`](./83-session-track-two-state-hover-glow-and-compact-icon-bars.md). Zero earlier rules are deleted.

## 1. Scope & Purpose

Prevents five recurring UI regressions across `gitmap`, `inspect-page`, and `bug-reporting-api`: nested bordered card-over-card wrapping, `> 2px` sibling misalignment, duplicate adjacent icons (`[↗][↗]`), verbose labels overflowing narrow action bars, double/clipped tooltips, and inconsistent or chalky hover glow. Encodes those checks into the reusable **`UHO-01..UHO-07` UI Hygiene Observer** contract.

## 2. §1 — Joined Action Capsule Geometry (Sessions `#22` Gold Standard)

Every multi-action bar (`copy`, `delete`, `edit`, `share`, `open`, `download`, `qr`, `refresh`) MUST collapse into one joined capsule strip:

| Property | Required Value |
| :--- | :--- |
| Container | `display: inline-flex; align-items: stretch; gap: 0; flex-wrap: nowrap; border: 1px solid var(--ds-border-strong); border-radius: 6px; background: var(--ds-subpanel);` |
| Cell size | `width: 28px; height: 26px;` (`min-height: 26px; padding: 0;`) for icon-only cells; compact split triggers (`Icon` + `▾`) match exact `26px` height |
| Internal divider | `border: 0; border-left: 1px solid var(--ds-border);` on cells after the first (`:first-child` has `border-left: 0`) — NEVER `!border-0` |
| Edge radii | First cell `5px 0 0 5px`, last cell `0 5px 5px 0`, middle cells `0` |
| States | Neutral rest surface -> per-tone hover fill, `transition: 300ms var(--ease-std)`, `transform: none` |
| Labels | Vector icon (`12px..16px`) + `aria-label` + custom tooltip; omit verbose text (`Copy Link`, `Download .md`) inside compact strips |

## 3. §2 — Two-State Obsidian Hover Glow (`#181e29 -> #0e131b`)

All buttons, capsules, and interactive row actions follow Spec `83` strictly:

- **Rest:** `linear-gradient(180deg, #181e29 0%, #0e131b 100%)` via `--ds-*` tokens, `1px solid rgba(255, 255, 255, 0.11)`, quiet `inset 0 1px 0 rgba(255, 255, 255, 0.08)`, top `1px` specular `::before` hairline at `opacity: 0.32`.
- **Hover:** Subtle accent-tinted Obsidian wash, top `::before` hairline `opacity: 1`, accent rim glow `<= 20%` alpha, `transform: none`, `transition: 300ms cubic-bezier(0.22, 1, 0.36, 1)`.
- **Focus-visible:** `2px solid var(--ds-accent)` with `outline-offset: 2px`.
- **Reduced motion:** Disable transitions under `@media (prefers-reduced-motion: reduce)`.
- **Banned:** White-on-white glare (`> 20%` white inset/outer shadow), diagonal chalky wash overlays, `transform` lift/scale/bounce, or light-fill hover flashes on dark buttons.

## 4. §3 — Flat Non-Nested Cards & `<= 2px` Alignment

- **Maximum 2 Visible Planes:** Drawers, trays, studios, tabs, and popovers MUST NOT stack `>= 3` nested visible bordered (`borderWidth >= 1px`, alpha `> 0.04`) or distinct-background containers within `<= 32px` total inset.
- **Hairline Separation:** Flatten inner groups directly onto the parent surface and separate sections with `1px` `border-top` hairline dividers and whitespace instead of box-in-box cards.
- **Edge & Row Alignment:** Sibling controls in every horizontal flex/grid bar MUST stay within `<= 2px` vertical center delta (`|centerA - centerB| <= 2`) and `<= 2px` height delta (`|heightA - heightB| <= 2`), aligned to one shared horizontal gutter.
- **Single Canonical Control:** Never duplicate action strips (`DS`/`Export`/`Refresh` across header + sub-bar) or dual preset selectors (`<select>` + chip row) for the same state inside one view.

## 5. §4 — Zero Double Tooltips, Viewport Clamping & Distinct Icons

- **Zero Double Tooltips:** NEVER place a non-empty native HTML `title=` attribute on an element that carries or lives inside `<RichTooltip>`, `<Tooltip>`, `aria-describedby`, `data-tooltip`, or a hover popover trigger.
- **Viewport Clamping:** Custom tooltips delay `180–250ms`, use dark Obsidian surface (`>= 4.5:1` contrast), `pointer-events: none` on non-interactive bubbles, flip `top <-> bottom` when colliding with viewport edges, and clamp `left` to `[8, vw - tipWidth - 8]` (`8px` gutter).
- **Distinct Sibling Glyphs:** Adjacent icon-only buttons or links in the same toolbar MUST render distinct normalized SVG geometries (`[↗][↗]` is banned — e.g. Slides uses `<IconSlides>`, Guide uses `<IconBookOpen>` or `<IconExternal>`).

## 6. §5 — Reusable `UHO-01..UHO-07` Observer & Playwright Contract

Any codebase adopting this spec runs the same deterministic read-only DOM detector both in live UX audits and in CI/Playwright (`exit 1` on any violation):

| Rule ID | Name | Detection Predicate | Severity |
| :--- | :--- | :--- | :--- |
| `UHO-01` | Nested Card Over-Wrapping | `>= 3` visible bordered or distinct-bg ancestor layers within `<= 32px` total inset | `high` |
| `UHO-02` | Duplicate Adjacent Icons | `>= 2` sibling icon-only controls share identical normalized SVG `<path d>` / geometry fingerprint | `high` |
| `UHO-03` | Verbose Truncated Icon Action | Obvious action label (`copy`, `delete`, `edit`, `share`, `open`, `download`, `qr`, `refresh`, `close`, `settings`) causes `scrollWidth > clientWidth` or bar overflow | `medium` |
| `UHO-04` | Double or Clipped Tooltip | Non-empty `title=` inside custom tooltip/popover trigger OR rendered tooltip rect outside `[0..vw, 0..vh]` | `high` |
| `UHO-05` | Row / Edge Misalignment | Visible sibling controls in same horizontal row drift `> 2px` in vertical center or height | `medium` |
| `UHO-06` | Duplicate Action Strip | Repeated normalized control label, target `href`, or dual preset selector driving identical state in one view | `high` |
| `UHO-07` | Hover Glow & Lift Contract | Button hover has `transform !== "none"` or white glare shadow alpha `> 0.20` | `medium` |

### Reference Capsule & Specular Rule

```css
.ds-capsule {
  display: inline-flex;
  align-items: stretch;
  gap: 0;
  flex-wrap: nowrap;
  border: 1px solid var(--ds-border-strong);
  border-radius: 6px;
  background: var(--ds-subpanel);
}

.ds-capsule > .ds-capsule-cell {
  position: relative;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 28px;
  height: 26px;
  border: 0;
  border-left: 1px solid var(--ds-border);
  border-radius: 0;
  transform: none;
  transition:
    background-color 300ms cubic-bezier(0.22, 1, 0.36, 1),
    color 300ms cubic-bezier(0.22, 1, 0.36, 1),
    box-shadow 300ms cubic-bezier(0.22, 1, 0.36, 1);
}

.ds-capsule > .ds-capsule-cell:first-child {
  border-left: 0;
  border-radius: 5px 0 0 5px;
}

.ds-capsule > .ds-capsule-cell:last-child {
  border-radius: 0 5px 5px 0;
}
```

## 7. Automated Verification Gates

- [ ] **Read-Only Live Probe:** `UHO-01..UHO-07` mutates zero host-page DOM nodes and caps candidate scans (`<= 120` elements, `<= 25` findings).
- [ ] **Tooltip Hover Gate:** Playwright hovers every tooltip trigger and asserts `rect.left >= 0 && rect.top >= 0 && rect.right <= vw && rect.bottom <= vh` plus zero `title=` collisions.
- [ ] **Glow & Alignment Gate:** Playwright checks `transform === "none"`, white shadow alpha `<= 0.20`, sibling delta `<= 2px`, nested border depth `< 3`, and distinct adjacent SVG fingerprints.
- [ ] **Screenshot Audit:** Save fresh PNGs, open every PNG visually, and re-run until `0` violations (`exit 0`).

## 8. Cross-Repo Adoption Matrix

| Repo | Adoption Surface |
| :--- | :--- |
| `gitmap` | Canonical SSOT (`02-spec/07-design-system/84-...md`) synced to downstream repos |
| `inspect-page` | `collect-ui-hygiene.ts`, `audit/rules/ui-hygiene-observer.ts`, `InspectAudit.tsx` (`UI Hygiene` filter), AI prompts, `RichTooltip.tsx`, `GuidePublishedActionsBar.tsx`, Playwright `spec103-ui-hygiene-observer-qa.py` |
| `bug-reporting-api` | Flat React drawers/tabs, `.br-capsule` compact strips, `<Tooltip>` migration, Spec `83`/`84` CSS hover glow, `strictly-avoid.md` local rules |
