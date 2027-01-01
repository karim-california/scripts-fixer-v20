# 79 — Flat Upload Logger, Inline-Editable Session Tables & Debug Recorder HUD UX

> **Additive Contract (`64-`, `71-`):** This specification extends [`00-universal-ai-contract.md`](./00-universal-ai-contract.md), [`64-universal-ui-polish-mindmap-and-bug-recorder.md`](./64-universal-ui-polish-mindmap-and-bug-recorder.md), and [`71-bug-recorder-media-truth-gate.md`](./71-bug-recorder-media-truth-gate.md) additively. Zero earlier rules are deleted or weakened. Every constraint below is written as a mechanical rule so low-tier AI models can apply and verify it without guessing.

---

## 1. Flat Architectural Diagnostics & Upload Logger

Diagnostics and upload modals are operational tools, not marketing cards. Keep surfaces flat, rectangular, hairline-divided, and scannable.

### 1.1 DO / DON'T Contract

| Area | DON'T (Banned) | DO (Required) |
| :--- | :--- | :--- |
| **Container Nesting** | Nest `rounded-[10px]` modal -> `rounded-[6px]` colored-border cards -> `rounded-[6px]` metadata tiles -> `rounded-full` pills. | Use flat architectural surfaces: `rounded-[2px]` outer container max, single `1px` outer border, `border-b` / `divide-y` / `gap-px` hairline dividers, flat `border-l-2` status accent stripe on rows. |
| **Title Header Band** | Mix modal title, slug, metadata chips, and status pills into one flat ungrouped row. | Pin a dedicated **Top Title Header Band** (`border-b`, darker/elevated header tint) with primary modal title on top (`Upload Diagnostics`), human session title directly beneath, muted slug only when distinct from the title, flat status badge (`rounded-[2px]`), and close button. |
| **Metadata Layout** | Render key/value metadata as floating rounded pill-tiles with separate colored borders. | Render metadata in a flush hairline-divided strip (`grid` + `gap-px` hairlines backed by the border color). |
| **Trace Output Well** | Wrap logs inside a padded inner rounded card with nested bordered boxes. | Render trace output in a full-bleed flat monospace well (`rounded-none`, readable `text-[12.5px] leading-relaxed`; explicit monospace-well exception to `64-`'s `13px` prose floor). |
| **Footer Actions** | Scatter action buttons inside the scroll body or float pill buttons over logs. | Pin a flat `border-t` footer bar with aligned controls: `Copy Diagnostics`, `Retry`, and `Close` (`transform: none` on hover). |
| **Progress Bar** | Use thick rounded capsules (`h-3 rounded-full`), gradients, shimmer, or indeterminate fake progress. | Use flat bars (`h-1.5 rounded-none`) with honest solid semantic fill: `sky` active, `emerald` synced, `amber` auth paused, `rose` failed. |
| **Minimized Upload Bar** | Float a `rounded-full` pill that looks bubbly and clutters captured screenshots. | Keep minimized upload bar flat (`rounded-[2px]`, single `1px` border, hairline progress strip flush along bottom edge). |

### 1.2 Canonical Wireframe

```text
+------------------------------------------------------------------------+
| Upload Diagnostics                                  [ SYNCED ]   [ x ] | <- Top Title Header Band
| Checkout Flow Button Misalignment                                      |    (elevated tint, border-b)
| checkout-flow-button-misalignment                                      |    (muted slug only if distinct)
+------------------------------------------------------------------------+
|████████████████████████████████████████████░░░░░░░░░░░░░░░░░░░░░░░░░░░░| <- h-1.5 rounded-none flat bar
+------------------+------------------+------------------+---------------+
| STATE            | UPLOADED         | CHUNKS           | DURATION      | <- Flush hairline grid strip
| Synced           | 14.2 MB / 14.2   | 8 / 8 (2 MB)     | 00:04.2       |    (gap-px, no pill tiles)
+------------------+------------------+------------------+---------------+
|▌ 17:42:01.104  verify   Manifest truth gate passed (6/6 PNG verified)  | <- border-l-2 status rows
|▌ 17:42:02.418  upload   Chunk 8/8 acknowledged (HTTP 200)              |    (divide-y hairlines)
|▌ 17:42:03.009  sync     Remote record updated (ID: BUG-1042)           |
+------------------------------------------------------------------------+
| [17:42:01.104] INFO  captureBarrier.flushAll() settled in 118ms        | <- Full-bleed flat monospace
| [17:42:01.209] INFO  manifest.verify expected=6 persisted=6 missing=0  |    well (rounded-none,
| [17:42:03.009] INFO  upload.complete status=200 id=BUG-1042            |    text-[12.5px] leading-relaxed)
+------------------------------------------------------------------------+
| [ Copy Diagnostics ]                          [ Retry ]      [ Close ] | <- Flat border-t footer bar
+------------------------------------------------------------------------+

Minimized upload bar (flat, never rounded-full):
+--------------------------------------------------------+
| Upload: 3 of 8 chunks  ·  38%   [ Open ]  [ Pause ]    |
|██████████████████████░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░|
+--------------------------------------------------------+
```

### 1.3 Semantic CSS / Tailwind Token Mapping

Keep `--ds-*` tokens from `64-` as the SSOT. Apply discrete transitions only (`transition: color, background-color, border-color, opacity, box-shadow;`; `transition: all` is banned).

| Role | CSS Token / Value | Tailwind Classes |
| :--- | :--- | :--- |
| Outer modal shell | `--ds-surface`, `1px solid var(--ds-border)` | `rounded-[2px] border border-slate-300 dark:border-zinc-800 bg-[var(--ds-surface)]` |
| Top Title Header Band | Elevated/darker header tint | `border-b border-slate-300 dark:border-zinc-800 bg-slate-100 dark:bg-zinc-950 px-4 py-3` |
| Metadata grid strip | Hairline `gap-px` separator | `grid grid-cols-2 sm:grid-cols-4 gap-px bg-slate-300 dark:bg-zinc-800 border-b border-slate-300 dark:border-zinc-800` |
| Metadata cell | Flat opaque cell surface | `bg-[var(--ds-surface)] px-3 py-2 text-[13px] tabular-nums` |
| Event row (active) | Solid `sky` left stripe | `border-l-2 border-l-sky-500 border-b border-slate-200 dark:border-zinc-800/80 px-3 py-2` |
| Event row (synced) | Solid `emerald` left stripe | `border-l-2 border-l-emerald-500 border-b border-slate-200 dark:border-zinc-800/80 px-3 py-2` |
| Event row (auth paused) | Solid `amber` left stripe | `border-l-2 border-l-amber-500 border-b border-slate-200 dark:border-zinc-800/80 px-3 py-2` |
| Event row (failed) | Solid `rose` left stripe | `border-l-2 border-l-rose-500 border-b border-slate-200 dark:border-zinc-800/80 px-3 py-2` |
| Progress track & fill | Solid semantic fill, zero radius | Track: `h-1.5 w-full rounded-none bg-slate-200 dark:bg-zinc-800`; Fill: `bg-sky-500` / `bg-emerald-500` / `bg-amber-500` / `bg-rose-500` |
| Monospace trace well | Full-bleed log canvas | `rounded-none bg-slate-950 text-slate-100 font-mono text-[12.5px] leading-relaxed p-4 overflow-auto` |
| Footer bar | Flat action bar | `flex items-center justify-between border-t border-slate-300 dark:border-zinc-800 bg-[var(--ds-surface-muted)] px-4 py-2.5` |
| Minimized upload bar | Flat compact bar | `rounded-[2px] border border-slate-300 dark:border-zinc-800 bg-[var(--ds-surface)] overflow-hidden` |

---

## 2. Session List Table & Inline Editing (`Recorded Bug Sessions`)

### 2.1 Column Anatomy

Render sessions in a flat hairline-divided table (`divide-y`, `rounded-[2px]` outer border, zero nested per-row cards):

| Column | Content & Rules |
| :--- | :--- |
| `SESSION` | Monotonic non-colliding ID badge (`tabular-nums`), editable human session title (with subtle always-visible pencil), optional muted timestamp/owner sub-line. |
| `SUMMARY & ROUTE` | Concise human summary plus route path (monotonic wrap/truncate; zero raw JSON blobs). |
| `CATEGORY` | Human-readable category label (zero underscores), double-click inline `<select>` trigger. |
| `ACTIVITY` | Compact `Step #N · Snap #M` verified media counts (`tabular-nums`) and honest sync status badge (`border-l-2` or flat `rounded-[2px]` chip). |
| `ACTIONS` | Flat single-icon/short-label controls (`Open`, `Upload`, `Retry`, `Delete`). Zero redundant glyphs. |

### 2.2 Double-Click Inline Rename (Title / Session Name)

1. **Discoverable Trigger:** Start editing on **double-click** of the title text OR **single-click** on the adjacent pencil button. The pencil button MUST stay subtly visible (`opacity-50 hover:opacity-100`). **NEVER** hide it with `opacity-0`.
2. **Propagation Guard:** Call `e.stopPropagation()` on edit trigger click/double-click and on the inline `<input>` wrapper so parent row inspect/open handlers NEVER fire.
3. **Keyboard Contract:**
   - `Enter`: trim and save if non-empty; show inline error if empty.
   - `Escape`: call `e.preventDefault()` and `e.stopPropagation()` so the parent modal stays open, then restore the original title and exit edit mode.
4. **Blur & Save-Button Race Guard:**
   - On `blur`: save ONLY if `trimmed !== original && trimmed.length > 0`; otherwise cancel quietly without calling the API.
   - Put `onMouseDown={(e) => e.preventDefault()}` on the inline `Save` button so clicking `Save` does not fire input `blur` before `onClick`.

```tsx
function handleRenameKeyDown(event: React.KeyboardEvent<HTMLInputElement>): void {
  if (event.key === 'Enter') {
    event.preventDefault();
    event.stopPropagation();
    void commitRename();

    return;
  }

  if (event.key === 'Escape') {
    event.preventDefault();
    event.stopPropagation();
    cancelRename();
  }
}
```

### 2.3 Double-Click Inline Category Picker

1. **Trigger:** Double-click the `CATEGORY` cell (with `e.stopPropagation()` so parent row never opens) to swap the label for an inline `<select>` (`rounded-[2px]`, auto-focused).
2. **Options:** Populate `<option value={slug}>{humanLabel}</option>`. Store canonical slug in backend/DB; display human label only.
3. **Save Semantics:** `onChange` persists immediately with `isSaving = true`.
4. **Error-Safe Cancel:** `Escape` (`preventDefault` + `stopPropagation`) and `blur` cancel editing ONLY when `isSaving` is `false` — guard while saving so an error message remains visible on failure instead of silently closing the editor.

### 2.4 Zero Underscore Visible Label Law

Raw slugs (`ui_glitch`, `inspection_defect`, `crash_or_error`, `workflow_confusion`, `foo_bar`) MUST **NEVER** appear in UI tables, filter bars, dropdown menus, status badges, tooltips, or exported human messages.

**Required Normalization Pipeline:**
1. Store the canonical lowercase slug in the backend/SQLite DB (e.g., `ui_glitch`).
2. When rendering, normalize the lookup key by lowercasing and stripping `_`, `-`, and spaces (e.g., `ui_glitch` -> `uiglitch`).
3. Look up the normalized key in the explicit display-label map.
4. If absent, split on `_`, `-`, and whitespace, Title Case each word, and preserve technical acronyms in uppercase: `UI`, `API`, `QR`, `OCR` (extend via one shared constant list).

| Raw DB Slug | Normalized Lookup Key | Rendered UI Label |
| :--- | :--- | :--- |
| `ui_glitch` | `uiglitch` | `UI Glitch` |
| `inspection_defect` | `inspectiondefect` | `Inspection Defect` |
| `crash_or_error` | `crashorerror` | `Crash or Error` |
| `workflow_confusion` | `workflowconfusion` | `Workflow Confusion` |
| `ocr_api_timeout` | `ocrapitimeout` | `OCR API Timeout` *(fallback)* |

### 2.5 Single Icon + Label Rule

NEVER pair an icon with a matching text glyph or emoji.

| DON'T (Duplicated) | DO (Clean) |
| :--- | :--- |
| `<Check /> Sent ✓` | `<Check /> Sent` |
| `<AlertTriangle /> ⚠ Failed` | `<AlertTriangle /> Failed` |
| `<X /> Close ×` | `<X /> Close` |
| `<Pencil /> ✎ Edit` | `<Pencil /> Edit` |

---

## 3. Debug Recording Tool Floating HUD Blueprint

The compact single-row **white floating HUD** is the canonical recorder surface. It works exceptionally well over dark engineering workspaces because the crisp light surface provides instant figure-ground contrast, keeps canvas real estate unobstructed, and lets operators read elapsed time, sequence ID, and verified capture counts in one horizontal glance.

### 3.1 Single-Row Anatomy

```text
+---------------------------------------------------------------------------------+
| ⋮⋮ | ● REC 01:42 | [ BUG-1043 ] | Step #7 · Snap #12 | 📷 📝 🎤 ⏸ ■ ✓ ⋯ ─     |
+---------------------------------------------------------------------------------+
  1         2             3                  4             5  6  7  8 9 10 11 12
```

1. **Drag grip (`⋮⋮`):** Pointer-draggable handle clamped inside the viewport; **double-click** resets HUD to its default corner (`bottom-4 right-4`).
2. **Live timer (`REC mm:ss`):** `tabular-nums`, solid semantic dot (opacity-only pulse per `64-`; zero scale/translate).
3. **Editable sequence ID badge:** Shows live `max(local, server) + 1` ID (e.g., `BUG-1043`); click/double-click edits in place with the same `Enter`/`Escape` stop-propagation contract.
4. **Live verified counter (`Step #N · Snap #M`):** `tabular-nums`, reflects persisted counts from the capture pipeline in `71-`.
5. **Snapshot** (`📷` icon button, `title` + `aria-label`).
6. **Note** (`📝` icon button to attach a typed operator note).
7. **Mic** (`🎤` voice note toggle).
8. **Pause** (`⏸` pauses/resumes capture without clearing session).
9. **STOP** (`■` stops cleanly and awaits `CaptureBarrier.flushAll()` per `71-`).
10. **Send** (single-checkmark `✓` icon — never doubled with a text checkmark).
11. **Overflow menu** (`⋯` secondary actions: diagnostics, discard, settings).
12. **Collapse** (`─` minimizes to compact drag chip without interrupting recording).

### 3.2 Spatial, Accessibility & Capture Exclusion Rules

- **Surface & Motion:** White surface (`#ffffff`) with `#181208` ink (`> 15:1` contrast), crisp `1px solid #cbd5e1` border, `rounded-[2px]` or `rounded-[4px]` max (no bubbly `rounded-full` bar), `transform: none` on hover, solid `2px` `:focus-visible` outline.
- **Zero-Collision Toast Contract:** Tag the floating HUD and minimized upload bar with `data-toast-obstacle`. Keep a minimum **`16px` gap** between any toast notification and the bounding rect of every `[data-toast-obstacle]` element; never overlap modal submit buttons.
- **Viewport Clamping & Reset:** Clamp dragged coordinates inside viewport bounds (accounting for `16px` margin) on drag and window resize. Double-click the drag grip to reset position.
- **Capture Exclusion Contract:** Mark the floating HUD, minimized bar, and all recorder modals with BOTH `data-recorder-ui="true"` and `data-audit-ignore="true"` so DOM listeners, visual audits, and capture serialization skip recorder chrome.

---

## 4. Descriptive Auto-Naming & Non-Colliding Short IDs

Generic truncated prefixes and static `001` names destroy scannability across tables, badges, and logs.

| Area | DON'T (Colliding / Generic) | DO (Unique / Descriptive) |
| :--- | :--- | :--- |
| **Short Project / Session Badges** | `id.slice(0, 6)` -> `prj-pattern-alpha` and `prj-pattern-beta` both become `PRJ-PA`. | Prefer an explicit unique `projectCode`. If missing, strip shared/known prefixes (`prj-`, `project-`, `pattern-`, or longest common prefix across visible IDs) before truncating, then uppercase distinct trailing characters. |
| **Auto-Named Simulations & Sessions** | Default to static `001 simulation` or `bug-001` when context exists. | Derive descriptive names from the active preset, tool, or track (e.g., `Seal Inspect · Edge Drop`). |
| **Monotonic Sequence Numbers** | Hardcode `001`, count only local rows, or reset on reload. | Compute `max(localSequence, serverSequence) + 1` scoped **per user + per category** so IDs never collide offline or across reloads. |

---

## 5. Low-Tier AI Self-Audit Checklist

Verify every box mechanically before marking a UI task complete:

- [ ] **1.** Does every upload/diagnostics modal avoid nested `rounded-[10px]` -> `rounded-[6px]` -> `rounded-full` boxes, staying at `rounded-[2px]` outer container max with `1px` hairlines?
- [ ] **2.** Is there a dedicated **Top Title Header Band** (`border-b`, elevated/darker tint) with modal title above, human session title beneath, and slug shown only when distinct?
- [ ] **3.** Is metadata rendered in a flush `grid` + `gap-px` hairline strip (zero floating pill-tiles)?
- [ ] **4.** Are trace logs rendered in a full-bleed flat monospace well (`rounded-none`, `text-[12.5px] leading-relaxed`) above a flat `border-t` footer (`Copy Diagnostics`, `Retry`, `Close`)?
- [ ] **5.** Are progress bars flat (`h-1.5 rounded-none`) with solid semantic fills (`sky` / `emerald` / `amber` / `rose`), and is the minimized upload bar `rounded-[2px]` (never `rounded-full`)?
- [ ] **6.** Does the `Recorded Bug Sessions` table use the exact columns `SESSION | SUMMARY & ROUTE | CATEGORY | ACTIVITY | ACTIONS`?
- [ ] **7.** Do title double-click and always-visible pencil (`opacity-50`, never `opacity-0`) support inline rename with `Enter` save, `Escape` stop-propagation cancel, safe `blur`, `onMouseDown` `preventDefault` on Save, and row-click isolation?
- [ ] **8.** Does category double-click open an inline `<select>` with human labels that saves on `onChange` and guards cancel/blur while `isSaving` is `true`?
- [ ] **9.** Are zero raw underscore slugs (`ui_glitch`, `foo_bar`, etc.) visible anywhere in tables, filters, dropdowns, badges, or exported human text, with acronyms (`UI`, `API`, `QR`, `OCR`) preserved in uppercase?
- [ ] **10.** Are zero icon + text-glyph duplicates present (e.g., no `<Check />` alongside `"Sent ✓"`)?
- [ ] **11.** Does the floating white recorder HUD include `data-toast-obstacle`, `data-recorder-ui="true"`, `data-audit-ignore="true"`, `16px` toast clearance, drag + viewport clamp + double-click reset, `tabular-nums`, and single-icon controls?
- [ ] **12.** Are all short badges collision-free (never naive `id.slice(0, 6)` over shared prefixes) and all default names descriptive with `max(local, server) + 1` per-user + per-category numbering?
