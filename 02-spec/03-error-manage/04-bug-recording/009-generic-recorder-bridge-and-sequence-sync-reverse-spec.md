# 009 — Generic Recorder Bridge, Parallel Upload & Sequence Sync Reverse Specification

> **Purpose & Portability:** This specification is a vendor-agnostic, stack-independent, copy-paste-ready blueprint for connecting any **Client HUD** to a **Local Companion Bridge** and a **Remote Telemetry Server**. It intentionally avoids product-specific names, tenant slugs, or hardcoded domains so any engineer or low-tier AI model can implement, audit, or port the full contract without guessing.

| Field | Value |
| :--- | :--- |
| **Document ID** | `009` |
| **Status** | Active (Low-Tier AI & Blind-AI Ready) |
| **Companion UX Spec** | [`../../07-design-system/79-flat-upload-logger-inline-edit-and-recorder-hud-ux.md`](../../07-design-system/79-flat-upload-logger-inline-edit-and-recorder-hud-ux.md) |
| **Companion Summary** | [`../../27-bug-reporting/11-client-server-bridge-ux-and-sequence-contract.md`](../../27-bug-reporting/11-client-server-bridge-ux-and-sequence-contract.md) |
| **Related Schemas** | [`./001-bug-record-schema-spec.md`](./001-bug-record-schema-spec.md), [`./002-recording-pipeline-spec.md`](./002-recording-pipeline-spec.md), [`./004-ui-hud-and-explorer-spec.md`](./004-ui-hud-and-explorer-spec.md), [`./005-cli-and-cross-stack-adapters-spec.md`](./005-cli-and-cross-stack-adapters-spec.md), [`../../07-design-system/71-bug-recorder-media-truth-gate.md`](../../07-design-system/71-bug-recorder-media-truth-gate.md) |

### Generic Placeholder Tokens

| Token | Meaning | Example Format |
| :--- | :--- | :--- |
| `<BASE_URL>` | HTTPS origin of the Remote Telemetry Server | `https://telemetry.example.invalid` |
| `<LOCAL_PORT>` | Loopback port of the Local Companion Bridge | `17400` |
| `<SCOPE_ID>` | Short opaque tenant/project scope identifier | `scp-01` |
| `<COMPANY>/<PRODUCT>` | Legacy/canonical two-segment scope path | `acme-org/widget-app` |
| `<USER_KEY>` | Stable user identifier (account ID or local profile key) | `usr-98a4f2` |
| `<INITIALS>` | Uppercase user initials for human sequence badges | `JS` |
| `<SESSION_ID>` | Client-generated local session UUID or slug | `ses-01j9k2m3` |
| `<ISSUE_ID>` | Remote server issue identifier returned on sync | `ISS-1042` |
| `<JOB_ID>` | Bridge upload job identifier for progress/log polling | `job-4c8d1e` |

---

## 1. System Topology & Connection Model

### 1.1 Three-Tier Architecture

The system separates UI capture, local durability, and remote multi-user sync into three strictly isolated tiers. The browser/desktop **Client HUD** never holds server master secrets and never writes directly to remote object storage.

```mermaid
flowchart LR
    HUD["Client HUD (Browser / Desktop UI)"]
    BR["Local Companion Bridge (127.0.0.1:<LOCAL_PORT>)"]
    LDB["Local SQLite + Media Store"]
    SRV["Remote Telemetry Server (<BASE_URL>/api/v1)"]
    RDB["Remote Database + Chunk/Object Store"]
    REL["Email / Webhook Relay"]

    HUD -->|"HTTP loopback + CSRF + Correlation ID"| BR
    BR -->|"Atomic temp+rename & SQLite"| LDB
    BR -->|"HTTPS Bearer JWT + Route Fallback"| SRV
    SRV -->|"Verified writes & sequence upsert"| RDB
    SRV -->|"Queued alerts & catalogs"| REL
```

**Loopback Guard (Mandatory on Local Companion Bridge):**
- Bind strictly to `127.0.0.1` (and `::1` only if explicitly enabled). Reject non-loopback `RemoteAddr` values with HTTP `403`.
- Validate `Host` against `127.0.0.1:<LOCAL_PORT>` / `localhost:<LOCAL_PORT>` to block DNS rebinding.
- Validate `Origin` against an explicit allowlist of local UI origins; reject unknown browser origins with HTTP `403`.
- Require a CSPRNG per-session `X-Bridge-CSRF` header on all mutating local calls (`POST`, `PUT`, `PATCH`, `DELETE`).
- Never emit wildcard `Access-Control-Allow-Origin: *` on authenticated or local-file endpoints.

### 1.2 Auth, Route Fallback, Single-Retry & `auth_paused` Auto-Resume

```mermaid
sequenceDiagram
    participant HUD as Client HUD
    participant BR as Local Companion Bridge
    participant SRV as Remote Telemetry Server

    HUD->>BR: POST /api/local/sessions/{sessionId}/push (X-Correlation-Id)
    BR->>SRV: POST /api/v1/{scopeId}/upload-chunk (Bearer JWT)
    alt Short route returns 404
        SRV-->>BR: 404 Not Found
        BR->>SRV: POST /api/v1/{company}/{product}/upload-chunk (fallback once)
    end
    alt Access token expired (401)
        SRV-->>BR: 401 Unauthorized
        BR->>SRV: POST /api/v1/auth/refresh
        alt Refresh succeeds
            SRV-->>BR: 200 New accessToken
            BR->>SRV: Replay original request once
        else Refresh fails
            BR->>BR: Mark job auth_paused (preserve local data)
            BR-->>HUD: State = auth_paused (Sign In to Resume)
        end
    else Surface-restricted 403 app-only code
        SRV-->>BR: 403 (code = APP_TOKEN_REQUIRED)
        BR->>SRV: Swap/acquire app-scoped token once & replay
        alt Still 403
            BR->>BR: Mark job auth_paused (preserve local data)
        end
    else Server acknowledges
        SRV-->>BR: 200 OK { status, message, data, errors: [] }
        BR-->>HUD: Job progress / synced event
    end
    HUD->>BR: POST /api/local/auth/login (user signs back in)
    BR->>BR: Auto-resume all auth_paused jobs in FIFO order
```

**Deterministic Connection Rules:**
1. **Short-Route First with `404` Fallback:** Always attempt `<BASE_URL>/api/v1/<SCOPE_ID>/<endpoint>` first. Fall back to `<BASE_URL>/api/v1/<COMPANY>/<PRODUCT>/<endpoint>` **only** on HTTP `404`, **at most once** per request. Never fall back on `401`, `403`, `422`, `429`, or `5xx`. Cache the resolved route mode (`short` or `compound`) per `<SCOPE_ID>` in memory with a periodic re-check TTL.
2. **Single-Retry on `401`:** When an authenticated call returns `401`, serialize concurrent refresh calls behind a single mutex so only one `POST /auth/refresh` runs. Store the new token pair atomically and replay the failed request **once**. Never retry a `401` loop.
3. **Single-Retry on Surface-Restricted `403`:** Distinguish generic permission denial (`403 FORBIDDEN`) from surface-restriction errors where `errors[].code` equals an app-only gate (e.g., `APP_TOKEN_REQUIRED` or `SURFACE_RESTRICTED`). On the app-only code, acquire or switch to the scoped client token and replay **once**. If still `403`, pause the job as `auth_paused` and surface sign-in guidance.
4. **`auth_paused` -> Auto-Resume Invariant:** If token refresh or surface re-auth fails, set job `state = "auth_paused"` in local SQLite, stop active upload retries, keep every local step, screenshot, and ZIP intact, and display a calm amber banner in the HUD/modal. As soon as `POST /auth/login`, `POST /auth/guest`, or `POST /auth/2fa/verify` succeeds, automatically re-enqueue every `auth_paused` job in FIFO order (`createdAt ASC`).

### 1.3 Standard Response Envelope & Correlation ID

Every HTTP endpoint on both the Local Companion Bridge and the Remote Telemetry Server returns this exact envelope (except raw binary downloads such as ZIP/GIF/PNG):

```json
{
  "status": "ok",
  "message": "Chunk 3 of 8 verified and stored",
  "data": {
    "uploadId": "upl-7a91c0",
    "chunkIndex": 2,
    "isDuplicate": false
  },
  "errors": []
}
```

On failure, `status` is `"error"` (or `"auth_paused"` when interactive re-auth is required), `data` is `null` or partial safe metadata, and `errors` is a non-empty array:

```json
{
  "status": "error",
  "message": "Chunk checksum mismatch; retry this chunk",
  "data": null,
  "errors": [
    {
      "code": "CHUNK_SHA256_MISMATCH",
      "field": "sha256",
      "detail": "Expected digest did not match uploaded byte stream",
      "isRetryable": true
    }
  ]
}
```

**Header Contract:**
- `X-Correlation-Id`: UUID v4 generated by the Client HUD (or bridge if absent). Pass unchanged through bridge -> server -> structured logs -> diagnostics modal. Echo back in every response header.
- `X-Idempotency-Key`: Optional UUID for mutating creates (`POST /save-local`, `POST /upload-complete`, `POST /email/send`, `POST /bugs/next-sequence`) so retried requests never create duplicate rows.
- `X-Client-Version`: SemVer string of the Client HUD / bridge build.

### 1.4 Mandatory Secret Scrubbing Rules

Apply scrubbing **before** writing to SQLite, emitting log lines, building diagnostics modal traces, copying to clipboard, generating ZIP bundles, or sending telemetry:

| Sensitive Category | Match Targets | Replacement |
| :--- | :--- | :--- |
| **Auth Headers** | `Authorization`, `Proxy-Authorization`, `Cookie`, `Set-Cookie`, `X-API-Key`, `X-Bridge-CSRF` | `[REDACTED]` |
| **Tokens & Keys** | Bearer JWTs (`eyJ...`), API keys, refresh tokens, webhook secrets, 2FA TOTP seeds | `[REDACTED_TOKEN]` |
| **Credentials** | Any JSON/form key matching `password`, `passwd`, `secret`, `token`, `passcode`, `privateKey`, `apiKey` (case-insensitive) | `[REDACTED]` |
| **URL Query Secrets** | Query params named `token`, `key`, `sig`, `signature`, `password`, `auth`, `code` | `?<param>=[REDACTED]` |
| **Email Prefixes** | `alice.smith@example.org` in logs/traces | `al***@example.org` (keep first 2 chars if local part length > 2, else `***@domain`) |
| **Inline Media Blobs** | Raw `data:image/...;base64,...` strings inside JSON logs or stack traces | `[IMAGE_DATA_OMITTED:<bytes>B]` |
| **Marked DOM Nodes** | `<input type="password">` and any element with `data-sensitive="true"` | `[SENSITIVE_INPUT]` |

---

## 2. UI/UX Architecture & Interaction Flows

All visual layout, flat border geometry, spacing, and accessibility tokens are governed by [`../../07-design-system/79-flat-upload-logger-inline-edit-and-recorder-hud-ux.md`](../../07-design-system/79-flat-upload-logger-inline-edit-and-recorder-hud-ux.md). This section defines the behavioral contract wired to the bridge endpoints.

### 2.1 Floating Recorder HUD

Render a single-row, crisp light floating bar (`#ffffff` background, `#181208` ink, `1px` border, `rounded-[2px]` or `rounded-[4px]` max — never `rounded-full`):

```text
+---------------------------------------------------------------------------------+
| ⋮⋮ | ● REC 01:42 | [ JS-043 ] | Step #7 · Snap #12 | 📷 📝 🎤 ⏸ ■ ✓ ⋯ ─         |
+---------------------------------------------------------------------------------+
```

| Control | Behavior & Endpoint Hook |
| :--- | :--- |
| **Drag grip (`⋮⋮`)** | Pointer-dragged, clamped within viewport (`16px` margin). Double-click resets to default corner. |
| **Live timer (`REC mm:ss`)** | `tabular-nums`, solid dot with opacity-only pulse (zero scale/bounce). |
| **Editable sequence ID badge** | Initialized from `GET /next-bug-title` / `POST /bugs/next-sequence` (e.g., `<INITIALS>-043` or `bug-043`). Double-click edits inline (`Enter` calls `PATCH /sessions/{sessionId}/title`; `Escape` stops propagation and reverts). |
| **Verified counter** | `Step #N · Snap #M` (`tabular-nums`), incremented only after persistence succeeds (never optimistic fabricated counts). |
| **Snapshot / Note / Mic** | Triggers manual snapshot, typed operator note, or voice segment capture into the active session. |
| **Pause / Stop** | Pause freezes capture listeners without clearing data. Stop awaits `CaptureBarrier.flushAll()`, seals `manifest.json`, and saves via `POST /save-local`. |
| **Send (`✓` single icon)** | Calls `POST /sessions/{sessionId}/push`. Never pair a checkmark icon with a second text checkmark glyph. |
| **Overflow (`⋯`) / Collapse (`─`)** | Overflow opens diagnostics, export, discard, and settings actions. Collapse shrinks to a flat drag chip without interrupting capture. |

**Mandatory DOM & Collision Attributes:**
- Stamp `data-recorder-ui="true"`, `data-audit-ignore="true"`, and `data-recorder-hud="true"` on the HUD, minimized upload bar, and all recorder modals/tooltips (plus `data-recorder-modal="true"` on modals) so listeners, visual audits, and screenshots exclude recorder chrome.
- Stamp `data-toast-obstacle` on the floating HUD and minimized upload bar. Every toast notification MUST maintain a minimum **`16px` clearance gap** from every `[data-toast-obstacle]` bounding rectangle and never overlap modal submit buttons.

### 2.2 Event & Step Detail Capture Pipeline

Execute capture strictly in this deterministic order:

1. **DOM Interaction Events:** Listen in capture phase for `click`, `input` (debounced, masked if password/sensitive), `change`, `keydown` (shortcuts/navigation), `hover`, `scroll`, route changes, and explicit operator `note` entries. Drop any target inside `[data-recorder-ui="true"]` or `[data-audit-ignore="true"]`.
2. **Console & Runtime Errors:** Intercept `console.error`, `console.warn` (bounded buffer), `window.onerror`, and `unhandledrejection`; record message, stack, timestamp, and active route (never fabricate line numbers; emit `line: 0, isInferred: true` when unknown).
3. **Network Telemetry:** Capture method, path (query secrets scrubbed), HTTP status, duration in ms, correlation ID, and byte size. Never record raw Authorization/Cookie headers or binary bodies.
4. **Dual-Resolution Snapshots (Zero `getDisplayMedia`):** Produce sanitized full-page capture plus viewport fallback (`captureMode`: `fullpage | viewport | crop | diagram`; never label synthetic captures `"fullscreen"`).
5. **`CaptureBarrier` Gate:** On Stop or Send, call `await captureBarrier.flushAll()` to drain every in-flight snapshot render, audio segment write, and step append before assembling `manifest.json`.
6. **Persist-First SHA-256 Deduplication:** Compute lowercase hex SHA-256 on raw decoded PNG bytes **before** stripping base64 strings or saving step JSON. Write unique images once as `media/<sha256>.png` using atomic temp + rename.
7. **Voice Segments:** Save segmented audio files (e.g., `audio/seg-001.webm`) with duration, byte size, SHA-256, and optional transcript text.
8. **Honest `manifest.json` Counts:** Record exact `expectedScreenshots`, `persistedScreenshots`, `missingScreenshots`, `dedupedScreenshots`, `totalSteps`, `hasMediaMismatch` (`missingScreenshots > 0`), and `isScrubbed: true`. Never claim 100% media completeness when `missingScreenshots > 0`.

### 2.3 Dropdown Reporting & Category Selector Menus

- **Catalog Hydration:** Call `GET /email/recipients-catalog` on modal open (and refresh when stale past TTL, e.g., `300s`). Populate four structured dropdown lists from the single response: `recipients`, `groups`, `categories`, and `roles`. Cache the last successful catalog in local SQLite for offline dropdown resilience.
- **Export / Share / Email / Notify Actions:** Each dropdown menu option maps 1:1 to a single bridge action (`export-gif`, `export-db`, `export-json`, `email/send`, `notifications/notify`). Show non-blocking progress outside `[data-toast-obstacle]`. If offline during email/notify, persist to `/notifications/queue` and display an explicit `Queued` badge rather than silently dropping the request.
- **Zero-Underscore Visible Label Law:** Raw slugs (`ui_glitch`, `crash_or_error`, `inspection_defect`, `workflow_confusion`) are allowed **only** in DB columns, API payloads, and `<option value="...">` attributes — **never** in visible labels, filter chips, badges, dropdown text, tooltips, or human-facing emails.

**Normalization Pipeline (Mandatory):**
1. Lowercase the raw slug and strip `_`, `-`, and spaces to form the lookup key (`ui_glitch` -> `uiglitch`).
2. Look up the key in the explicit display-label dictionary.
3. If missing, split on `_`, `-`, and whitespace, Title Case each word, and keep known acronyms uppercase (`UI`, `API`, `QR`, `OCR`, `URL`, `ID`, `JWT`, `HTTP`, `SQL`).

| Raw DB Slug | Normalized Key | Visible UI Label |
| :--- | :--- | :--- |
| `ui_glitch` | `uiglitch` | `UI Glitch` |
| `crash_or_error` | `crashorerror` | `Crash or Error` |
| `inspection_defect` | `inspectiondefect` | `Inspection Defect` |
| `workflow_confusion` | `workflowconfusion` | `Workflow Confusion` |
| `api_timeout_error` | `apitimeouterror` | `API Timeout Error` *(fallback)* |

### 2.4 Recorded Sessions Window & Inline Double-Click Editing

Follow Section 2 of [`79-flat-upload-logger-inline-edit-and-recorder-hud-ux.md`](../../07-design-system/79-flat-upload-logger-inline-edit-and-recorder-hud-ux.md):

- **Columns:** `SESSION | SUMMARY & ROUTE | CATEGORY | ACTIVITY | ACTIONS`.
- **Tabs:** `Local` (reads `GET /sessions` on bridge) and `Remote` (reads `GET /bugs/feed` on server via bridge), each with independent loading, empty, and error states.
- **Normalized Filter Bar:** Match filter query against raw slug, normalized key, AND rendered human label (plus title, route, and sequence ID) so typing `"ui glitch"` matches `ui_glitch`.
- **Inline Double-Click Title Rename:**
  1. Trigger on double-click of the title **or** single-click of the always-visible subtle pencil (`opacity-50 hover:opacity-100`; never `opacity-0`).
  2. Call `e.stopPropagation()` on trigger and input wrapper so parent row click never opens the session.
  3. `Enter`: trim, reject empty with inline message, call `PATCH /sessions/{sessionId}/title`.
  4. `Escape`: `e.preventDefault()` + `e.stopPropagation()` (keeps modal open!), restore original title, exit edit mode.
  5. `blur`: save only when `trimmed !== original && trimmed.length > 0`; otherwise cancel quietly.
  6. Attach `onMouseDown={(e) => e.preventDefault()}` to the inline Save button so blur never races ahead of click.
- **Inline Double-Click Category Picker:**
  1. Double-click the `CATEGORY` cell (`e.stopPropagation()`) to render an auto-focused `<select>` (`rounded-[2px]`) with `<option value={slug}>{humanLabel}</option>`.
  2. `onChange` immediately sets `isSaving = true` and calls `PATCH /sessions/{sessionId}/category`.
  3. Guard `Escape` and `blur` so they cancel **only** when `isSaving === false`; if the request fails, keep the editor open with the inline error visible.

### 2.5 Flat Upload Logger & Diagnostics Modal

Follow Section 1 of [`79-flat-upload-logger-inline-edit-and-recorder-hud-ux.md`](../../07-design-system/79-flat-upload-logger-inline-edit-and-recorder-hud-ux.md):

- **Outer Container:** Flat `rounded-[2px]` shell, `1px` border, zero nested rounded cards.
- **Top Title Header Band:** Elevated tint, `border-b`, modal title (`Upload Diagnostics`), human session title below, muted slug only when distinct from title, flat `rounded-[2px]` status badge, close button.
- **Progress Bar:** Flat `h-1.5 rounded-none` solid fill (`sky` active, `emerald` synced, `amber` auth paused, `rose` failed). Zero shimmer or fake indeterminate progress.
- **Hairline Metadata Strip:** `grid` + `gap-px` cells for `STATE`, `UPLOADED`, `CHUNKS`, `DURATION` (`tabular-nums`).
- **Phase Rows:** `border-l-2` solid semantic stripe + `divide-y` hairlines showing timestamp, phase, and summary.
- **Monospace Trace Well:** Full-bleed `rounded-none`, `text-[12.5px] leading-relaxed`, fed by `GET /uploads/{jobId}/log` (scrubbed lines only).
- **Pinned Footer Bar (`border-t`):** `Copy Diagnostics` (copies scrubbed JSON + trace), `Retry` (restarts failed job), `Cancel` (`POST /uploads/{jobId}/cancel`), `Dismiss` (`POST /uploads/{jobId}/dismiss`).
- **Calm `auth_paused` State:** Show amber left stripe and badge, clearly state `"Local recording is safely saved. Sign in to resume upload automatically."`, and provide a single `Sign In to Resume` action.
- **Minimized Upload Bar:** Flat `rounded-[2px]` bar with hairline bottom progress strip, tagged `data-toast-obstacle` and `data-recorder-ui="true"`.

---

## 3. Per-User + Per-Category Sequence Synchronization (`max(local, server) + 1`)

### 3.1 Identifier Format & Monotonicity Invariant

- **Format with initials:** `<INITIALS>-<NNN>` (zero-padded to at least 3 digits; grows naturally past 999, e.g., `JS-042`, `JS-1005`).
- **Format without initials:** `<CATEGORY_SHORT>-<NNN>` or `bug-<NNN>` (lowercase default when no profile initials exist).
- **Scope:** Strictly partitioned by `(UserKey, ProductScope, Category)` so user `A`'s UI glitches never advance user `B`'s counter or another category's sequence.
- **Golden Rule:** Neither client nor server may ever move `LastSequenceNumber` backwards. Every allocation chooses `winner = max(serverLast, clientLast)` and assigns `next = winner + 1`.

### 3.2 Schema Contract (`UserCategoryBugSequence`)

Both the Remote Telemetry Server and the Local Companion Bridge persist an identical logical record (local SQLite stores `ProductScope` matching the active `<SCOPE_ID>` or `"local"` when unlinked):

```sql
CREATE TABLE IF NOT EXISTS UserCategoryBugSequence (
    UserKey             TEXT    NOT NULL,
    ProductScope        TEXT    NOT NULL,
    Category            TEXT    NOT NULL,
    Initials            TEXT    NOT NULL DEFAULT '',
    LastSequenceNumber  INTEGER NOT NULL CHECK (LastSequenceNumber >= 0),
    UpdatedAt           TEXT    NOT NULL,
    PRIMARY KEY (UserKey, ProductScope, Category)
);
```

| Column | Type | Contract |
| :--- | :--- | :--- |
| `UserKey` | `TEXT` | Stable user identifier (never raw password; local fallback `"local-default"`). |
| `ProductScope` | `TEXT` | Normalized `<SCOPE_ID>` or `<COMPANY>/<PRODUCT>`. |
| `Category` | `TEXT` | Canonical lowercase slug (e.g., `ui_glitch`). Normalize before lookup. |
| `Initials` | `TEXT` | Uppercase 1–4 alphanumeric characters from user profile (empty string if unset). |
| `LastSequenceNumber` | `INTEGER` | Highest sequence number confirmed allocated (`>= 0`, strictly monotonic). |
| `UpdatedAt` | `TEXT` | RFC 3339 UTC timestamp (`2026-12-30T17:30:00Z`). |

### 3.3 Step-by-Step Synchronization Algorithm

```text
FUNCTION startNewSessionSequence(userKey, productScope, categorySlug, initials, isOnline):
    category = normalizeSlug(categorySlug)
    localLast = localDb.getLastSequence(userKey, productScope, category) // 0 if absent

    IF isOnline AND hasValidAuthToken:
        resp = POST /bugs/next-sequence {
            userKey: userKey,
            category: category,
            initials: initials,
            clientLastSequence: localLast,
            isSyncOnly: false
        }
        IF resp succeeds:
            nextSeq = resp.data.allocatedSequence // guaranteed >= max(serverLast, localLast) + 1
            localDb.upsertMonotonic(userKey, productScope, category, initials, nextSeq)
            RETURN { sequence: nextSeq, badge: resp.data.formattedId, isProvisional: false }

    // Offline or server unreachable fallback
    nextLocal = localLast + 1
    localDb.upsertMonotonic(userKey, productScope, category, initials, nextLocal)
    badge = formatBadge(initials, nextLocal)
    RETURN { sequence: nextLocal, badge: badge, isProvisional: true }

// Server-side atomic allocation handler (inside a DB transaction / row lock):
FUNCTION serverNextSequence(req):
    category = normalizeSlug(req.category)
    BEGIN TRANSACTION
        row = SELECT LastSequenceNumber FROM UserCategoryBugSequence
              WHERE UserKey = req.userKey AND ProductScope = scope AND Category = category
              FOR UPDATE // SQLite: BEGIN IMMEDIATE
        serverLast = row ? row.LastSequenceNumber : 0
        winner = MAX(serverLast, MAX(0, req.clientLastSequence))

        IF req.isSyncOnly == true:
            nextValue = winner
            allocated = 0
        ELSE:
            nextValue = winner + 1
            allocated = nextValue

        UPSERT UserCategoryBugSequence SET
            Initials = COALESCE(NULLIF(req.initials, ''), existing.Initials),
            LastSequenceNumber = nextValue,
            UpdatedAt = UTC_NOW()
    COMMIT
    RETURN {
        serverLastBefore: serverLast,
        clientLastSeen: req.clientLastSequence,
        winner: winner,
        allocatedSequence: allocated,
        lastSequenceNumber: nextValue,
        formattedId: formatBadge(req.initials, allocated > 0 ? allocated : nextValue),
        isSyncOnly: req.isSyncOnly
    }

// Reconnect reconciliation (runs silently after login or network recovery):
FUNCTION reconcileLocalSequencesOnReconnect(userKey, productScope):
    FOR EACH row IN localDb.listByUserAndScope(userKey, productScope):
        resp = POST /bugs/next-sequence {
            userKey: userKey,
            category: row.Category,
            initials: row.Initials,
            clientLastSequence: row.LastSequenceNumber,
            isSyncOnly: true
        }
        IF resp succeeds:
            localDb.upsertMonotonic(userKey, productScope, row.Category, row.Initials, resp.data.lastSequenceNumber)
```

### 3.4 State Transition Table

| Scenario | `localLast` | `serverLast` | `isOnline` | `isSyncOnly` | `winner` | `allocated` | `nextLocal` | `nextServer` | `isProvisional` | Badge |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| Fresh user, first online report | `0` | `0` | `true` | `false` | `0` | `1` | `1` | `1` | `false` | `JS-001` |
| Second device ahead on server | `3` | `7` | `true` | `false` | `7` | `8` | `8` | `8` | `false` | `JS-008` |
| Client ahead after offline work | `12` | `7` | `true` | `false` | `12` | `13` | `13` | `13` | `false` | `JS-013` |
| Offline start (no network) | `12` | `?` | `false` | `false` | `12` | `13` | `13` | `?` | `true` | `JS-013` |
| Reconnect silent reconcile | `13` | `10` | `true` | `true` | `13` | `0` | `13` | `13` | `false` | *(no new ID)* |
| Reconnect behind server | `5` | `14` | `true` | `true` | `14` | `0` | `14` | `14` | `false` | *(no new ID)* |
| No initials configured | `4` | `4` | `true` | `false` | `4` | `5` | `5` | `5` | `false` | `bug-005` |

### 3.5 Edge Cases

- **Server DB Reset:** Client holds `localLast = 19`; server has `0`. On next call, `winner = max(0, 19) = 19`, server jumps to `20`, preventing collision with historical exported bundles.
- **Concurrent Devices:** Because server wraps read-max-upsert in a serializable transaction (`BEGIN IMMEDIATE` on SQLite, `SELECT ... FOR UPDATE` on PostgreSQL/MySQL), two simultaneous starts receive `N+1` and `N+2` with zero duplicates.
- **Account Switch Mid-Session:** Keep sequence keys scoped to `UserKey`. Changing active account refreshes dropdown catalogs and future sequence lookups without rewriting already-sealed session IDs.
- **Unknown Category Slug:** Normalize to lowercase alphanumeric + underscore; reject empty category by defaulting to `"general"`.
- **Clock Skew:** Ordering depends strictly on integer `LastSequenceNumber`, never on client wall-clock timestamps.

---

## 4. Complete Generic Endpoint Reference Table

- **Remote base:** `<BASE_URL>/api/v1/<SCOPE_ID>/...` (with single `404` fallback to `<BASE_URL>/api/v1/<COMPANY>/<PRODUCT>/...`). Global auth/account routes sit directly under `<BASE_URL>/api/v1/auth/...`.
- **Local Companion Bridge base:** `http://127.0.0.1:<LOCAL_PORT>/api/local/...` (loopback + CSRF protected).

### Group A: Auth, Guest, 2FA, Profile Initials & Settings

| Method | Path | Scope / Auth | Purpose | Key Request Fields | Key Response Fields | Error / Retry Behavior |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `POST` | `/auth/login` | Remote / Public | Authenticate user and issue JWT pair | `email`, `password`, `totpCode?` | `accessToken`, `refreshToken`, `user`, `initials`, `is2faRequired` | `401` invalid creds (no retry); `429` clamp `Retry-After`; on success triggers `auth_paused` auto-resume |
| `POST` | `/auth/register` | Remote / Public | Create standard user account | `email`, `password`, `displayName`, `initials?` | `accessToken`, `refreshToken`, `user` | `409` duplicate email (no retry); `422` validation |
| `POST` | `/auth/guest` | Remote / Public | Issue scoped guest reporter session | `displayName?`, `scopeId` | `accessToken`, `refreshToken`, `isGuest`, `expiresAt` | `403` guest mode disabled; auto-resumes permitted `auth_paused` jobs |
| `POST` | `/auth/refresh` | Remote / Refresh | Rotate expired access token | `refreshToken` | `accessToken`, `refreshToken`, `expiresAt` | Single-flight mutex; `401` clears tokens & sets jobs `auth_paused` |
| `POST` | `/auth/logout` | Remote / Bearer | Revoke active refresh token | `refreshToken?` | `isLoggedOut` | Best-effort; always clear local session tokens |
| `GET` | `/auth/me` | Remote / Bearer | Inspect current user identity & roles | *(none)* | `userKey`, `displayName`, `initials`, `roles[]`, `isGuest` | `401` single refresh retry |
| `POST` | `/auth/2fa/setup` | Remote / Bearer | Generate TOTP provisioning secret | *(none)* | `provisioningUri`, `backupCodes[]` | Never log secret or backup codes |
| `POST` | `/auth/2fa/verify` | Remote / Bearer or Challenge | Verify 2FA code and activate session | `totpCode`, `challengeToken?` | `accessToken`, `refreshToken`, `is2faEnabled` | `401`/`422` wrong code; `429` rate limit |
| `POST` | `/auth/2fa/disable` | Remote / Bearer | Disable 2FA after re-verification | `password`, `totpCode` | `is2faEnabled` | `403` step-up required |
| `PATCH` | `/auth/profile` | Remote / Bearer | Update display name and sequence `initials` | `displayName?`, `initials?` | `userKey`, `displayName`, `initials` | Uppercase 1–4 alnum validation (`422` if invalid) |
| `GET` / `PUT` | `/settings` | Local or Remote / Auth | Read or persist client/bridge settings | `baseUrl`, `scopeId`, `uploadChunkBytes`, `isAutoResumeEnabled`, `defaultCategory` | Saved settings object (secrets masked) | Never echo raw API keys on `GET` |
| `GET` / `PUT` / `DELETE` | `/credentials` (`/{id}`) | Local / Loopback+CSRF | Manage OS-vault or encrypted saved credentials | `label`, `scopeId`, `authType`, `secret` | Masked summary (`id`, `label`, `hasSecret`) | Never return plaintext `secret` |
| `GET` / `POST` / `DELETE` | `/remembered-accounts` (`/{accountKey}`) | Local / Loopback+CSRF | Switch between saved local/remote profiles | `accountKey`, `displayName`, `initials`, `scopeId` | Account list without raw passwords/tokens | `DELETE` clears linked tokens cleanly |

### Group B: Local Session Recording, CRUD, Inline Rename/Category, Media & Exports

| Method | Path | Scope / Auth | Purpose | Key Request Fields | Key Response Fields | Error / Retry Behavior |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `GET` | `/sessions` | Local / Loopback | List locally recorded sessions | `query?`, `category?`, `syncState?`, `limit?`, `offset?` | `items[]` (ID, title, slug, category, `stepCount`, `snapCount`, `syncState`), `total` | Instant local SQLite read; never blocks on upload threadpool |
| `GET` | `/sessions/{sessionId}` | Local / Loopback | Load full session metadata, steps, manifest | *(none)* | `session`, `steps[]`, `manifest`, `media[]` | `404` if missing |
| `POST` | `/save-local` | Local / Loopback+CSRF | Seal and persist a recorded session locally | `sessionId`, `title`, `category`, `route`, `steps[]`, `screenshots[]`, `audio[]`, `manifest`, `sequenceId` | `sessionId`, `persistedScreenshots`, `missingScreenshots`, `hasMediaMismatch`, `bundleSizeBytes` | Atomic `.tmp` + rename per file; returns `422` if `sessionId` invalid |
| `POST` | `/import-zip` | Local / Loopback+CSRF | Import portable `.zip` session bundle into local DB | `multipart/form-data` (`file`) or `zipPath` (contained) | `sessionId`, `importedSteps`, `importedMedia`, `manifest` | Reject path traversal (`..`); verify SHA-256 entries |
| `GET` | `/next-bug-title` | Local / Loopback | Compute next sequence ID & descriptive default title | `category`, `userKey?`, `contextPreset?` | `sequenceId`, `sequenceNumber`, `suggestedTitle`, `isProvisional` | Calls remote `/bugs/next-sequence` if online; offline falls back to local `max + 1` |
| `PATCH` | `/sessions/{sessionId}/title` | Local / Loopback+CSRF | Inline double-click rename of session title | `title` | `sessionId`, `title`, `slug`, `updatedAt` | `422` if empty after trim; preserve original on failure |
| `PATCH` | `/sessions/{sessionId}/category` | Local / Loopback+CSRF | Inline double-click category update | `category` (canonical slug) | `sessionId`, `category`, `categoryLabel`, `updatedAt` | Keep inline `<select>` open with error on failure |
| `PATCH` | `/sessions/{sessionId}/machine` | Local / Loopback+CSRF | Update harvested machine/environment metadata | `os`, `arch`, `appVersion`, `hostLabel` (redacted) | `sessionId`, `machine`, `updatedAt` | Scrub usernames/tokens before write |
| `GET` | `/sessions/{sessionId}/screenshots-bundle` | Local / Loopback | Download ZIP of verified screenshots only | `isThumbnailsOnly?` | `application/zip` stream | `404` if no verified media |
| `GET` | `/sessions/{sessionId}/export-gif` | Local / Loopback | Render animated GIF preview from step captures | `fps?`, `maxWidth?` | `image/gif` stream | Offload encoding to worker threadpool |
| `GET` | `/sessions/{sessionId}/export-db` | Local / Loopback | Export self-contained SQLite snapshot for session | *(none)* | `application/octet-stream` (`.db`) | Scrub secrets prior to snapshot export |
| `GET` | `/sessions/{sessionId}/export-json` | Local / Loopback | Export scrubbed structured JSON report | `isIncludeMediaRefs?` | `application/json` | Zero inline raw base64 unless explicitly requested |
| `DELETE` | `/sessions/{sessionId}` | Local / Loopback+CSRF | Delete one local session and unreferenced media | *(none)* | `deletedSessionId`, `freedBytes` | `409` if actively uploading unless cancelled first |
| `DELETE` | `/sessions` | Local / Loopback+CSRF | Bulk delete local sessions | `isConfirmed: true`, `sessionIds[]?`, `isOnlySynced?` | `deletedCount`, `freedBytes` | Reject with `422` if `isConfirmed !== true` |

### Group C: Send-to-Server, Parallel Chunked Upload & Diagnostics

| Method | Path | Scope / Auth | Purpose | Key Request Fields | Key Response Fields | Error / Retry Behavior |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `POST` | `/bugs/next-sequence` | Remote / Bearer (or bridged) | Atomic `max(local, server) + 1` sequence sync | `userKey`, `category`, `initials`, `clientLastSequence`, `isSyncOnly` | `allocatedSequence`, `lastSequenceNumber`, `formattedId`, `winner`, `isSyncOnly` | Transactional upsert; idempotency-key safe; offline falls back locally |
| `POST` | `/upload-zip` | Remote / Bearer | Single-shot ZIP upload (`< 1,000,000` bytes) | `multipart/form-data` (`file`, `sessionId`, `sha256`, `metadataJson`) | `issueId`, `remoteUrl`, `bytesReceived`, `isSynced` | Bridge offloads to threadpool; retryable `{422, 429, 500, 502, 503, 504}` |
| `POST` | `/upload-chunk` | Remote / Bearer | Upload one `512 KB` chunk (4 parallel workers) | `uploadId`, `sessionId`, `chunkIndex`, `totalChunks`, `totalBytes`, `sha256`, `chunk` bytes | `uploadId`, `chunkIndex`, `receivedChunks`, `isDuplicate` | Race-safe `mkdir`; atomic `.tmp` + rename; `422` on SHA mismatch (retryable) |
| `POST` | `/upload-complete` | Remote / Bearer | Verify all chunks, assemble ZIP, publish issue | `uploadId`, `sessionId`, `totalChunks`, `totalSha256`, `metadata` | `issueId`, `sequenceId`, `status`, `bytesTotal`, `verifiedSha256` | Idempotent on replay; `422` lists `missingChunkIndices[]` for targeted re-upload |
| `POST` | `/sessions/{sessionId}/push` | Local / Loopback+CSRF | Orchestrate zip -> direct or chunked upload -> complete | `isForceReupload?`, `category?`, `title?`, `appendToIssueId?` | `jobId`, `state`, `routeStyle`, `isChunked` | Returns `202` immediately; UI polls `/uploads/active` and `/uploads/{jobId}/log` |
| `POST` | `/sessions/{sessionId}/append` | Local / Loopback+CSRF | Append new steps/media to an existing remote issue | `issueId`, `fromStepIndex` | `jobId`, `issueId`, `appendedSteps` | Reuses chunk pipeline when delta bundle `>= 1,000,000` bytes |
| `POST` | `/sessions/push-all-local` | Local / Loopback+CSRF | Push all unsynced and `auth_paused` local sessions FIFO | `isIncludeAuthPaused?` | `queuedJobIds[]`, `skippedCount` | Skips already-synced sessions; bounded concurrency |
| `GET` | `/sessions/sync-progress` | Local / Loopback | Aggregate counters across local sync queue | *(none)* | `activeCount`, `queuedCount`, `authPausedCount`, `failedCount`, `syncedCount` | Non-blocking RAM/SQLite snapshot |
| `GET` | `/uploads/active` | Local / Loopback | List active, paused, failed, and recent undismissed jobs | `isIncludeCompleted?` | `jobs[]` (`jobId`, `sessionId`, `title`, `state`, `bytesSent`, `bytesTotal`, `chunksDone`, `chunksTotal`, `durationMs`) | Drives minimized flat upload bar & modal header |
| `GET` | `/uploads/{jobId}/log` | Local / Loopback | Fetch scrubbed structured diagnostics & trace well lines | `afterSeq?`, `limit?` | `job`, `events[]`, `traceLines[]`, `isScrubbed` | Always scrubbed; safe for `Copy Diagnostics` |
| `POST` | `/uploads/{jobId}/cancel` | Local / Loopback+CSRF | Cooperatively stop in-flight workers and clean temps | *(none)* | `jobId`, `state: "cancelled"` | Leaves local session intact |
| `POST` | `/uploads/{jobId}/dismiss` | Local / Loopback+CSRF | Dismiss completed/failed job from tray UI | *(none)* | `jobId`, `isDismissed: true` | Never deletes session or remote issue |

### Group D: Remote Feed, Mutations, Cleanup & Delete

| Method | Path | Scope / Auth | Purpose | Key Request Fields | Key Response Fields | Error / Retry Behavior |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `GET` | `/bugs/feed` | Remote / Bearer | Paginated list of remote issues | `query?`, `category?`, `status?`, `assignee?`, `cursor?`, `limit?` | `items[]`, `nextCursor`, `total` | `401` single refresh retry; `404` route fallback |
| `GET` | `/bugs/stats` | Remote / Bearer | Dashboard aggregates by status & category | `since?` | `openCount`, `fixedCount`, `byCategory{}` | Cached short TTL on server |
| `GET` | `/bugs/{issueId}` | Remote / Bearer | Fetch single issue details & media index | *(none)* | `issue`, `steps[]`, `manifest`, `attachments[]` | `404` genuine missing issue (after route style resolved) |
| `PATCH` | `/bugs/{issueId}` | Remote / Bearer | Update remote issue title, category, severity, tags | `title?`, `category?`, `severity?`, `tags[]?` | Updated `issue` | `422` validation; `403` insufficient role |
| `POST` | `/bugs/{issueId}/mark-fixed` | Remote / Bearer | Transition remote issue to `fixed` | `resolutionNote?`, `fixedInVersion?` | `issueId`, `status: "fixed"`, `fixedAt` | Idempotent if already `fixed` |
| `POST` | `/bugs/{issueId}/reopen` | Remote / Bearer | Transition remote issue back to `open` | `reason?` | `issueId`, `status: "open"`, `reopenedAt` | Idempotent if already `open` |
| `POST` | `/bugs/{issueId}/reference` | Remote / Bearer | Link external ticket/PR/reference ID | `refType`, `refId`, `refUrl?` | `issueId`, `references[]` | Validate URL scheme (`https://` only) |
| `DELETE` | `/bugs/{issueId}` | Remote / Bearer | Delete single remote issue & attachments | *(none)* | `deletedIssueId`, `isDeleted` | `403` requires owner/admin role |
| `DELETE` | `/bugs/delete-all` | Remote / Admin | Wipe all issues in scope | `isConfirmed: true`, `confirmScopeId` | `deletedCount` | Reject if confirmation mismatch (`422`) |
| `POST` | `/bugs/cleanup-fixed` | Remote / Admin | Purge fixed issues older than retention window | `olderThanDays`, `isDryRun?` | `matchedCount`, `deletedCount`, `freedBytes` | Support `isDryRun: true` first |
| `GET` | `/bugs/{issueId}/download-zip` | Remote / Bearer | Stream portable `.zip` archive of remote issue | *(none)* | `application/zip` | Offload streaming; honor `Range` if supported |
| `POST` | `/bugs/{issueId}/pull-local` | Local / Loopback+CSRF | Download remote ZIP and import into local SQLite | `isOverwriteLocal?` | `sessionId`, `importedSteps`, `importedMedia` | Uses atomic temp file + path-traversal guard |

### Group E: Dropdown Catalogs, Notifications & Email Relay

| Method | Path | Scope / Auth | Purpose | Key Request Fields | Key Response Fields | Error / Retry Behavior |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `GET` | `/email/recipients-catalog` | Remote / Bearer (cached locally) | Hydrate recipient, group, category, role dropdowns | `scopeId?` | `recipients[]`, `groups[]`, `categories[]` (`{ slug, label }`), `roles[]`, `updatedAt` | Cache locally for offline dropdown UX; never return raw emails to unauthorized guests |
| `POST` | `/email/send` | Remote / Bearer | Relay formatted bug report email via server SMTP/API | `toIds[]`, `groupIds[]`, `subject`, `body`, `issueId?`, `isAttachSummary` | `messageId`, `sentCount`, `isQueued` | Scrub secrets; idempotency-key prevents double-send; queue offline |
| `GET` / `PUT` | `/notifications/config` | Local or Remote / Auth | Configure webhook, desktop, and email alert rules | `webhookUrl?`, `isDesktopEnabled`, `isEmailEnabled`, `events[]` | Saved config (webhook secret masked) | Validate HTTPS for external webhooks |
| `POST` | `/notifications/notify` | Local or Remote / Auth | Emit one event notification across configured channels | `eventType`, `issueId?`, `title`, `summary`, `severity` | `deliveryId`, `state` (`sent` or `queued`) | Fall back to persistent queue when offline |
| `GET` | `/notifications/queue` | Local / Loopback | Inspect pending/failed offline notifications | `state?` | `items[]`, `pendingCount` | Scrub target secrets before display |
| `POST` | `/notifications/flush` | Local or Remote / Auth | Flush queued server/webhook notifications | `maxBatch?` | `sentCount`, `failedCount`, `remainingCount` | Exponential backoff on `5xx`/`429` |
| `POST` | `/notifications/browser-flush` | Local / Loopback+CSRF | Drain notifications queued inside browser storage | `items[]` | `acceptedCount`, `dedupedCount` | Deduplicate by `clientEventId` |

### Group F: Telemetry, Errors, Releases, Benchmarks, Ephemeral Shares & Image Bundles

| Method | Path | Scope / Auth | Purpose | Key Request Fields | Key Response Fields | Error / Retry Behavior |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `POST` | `/errors/report` | Remote / Bearer or App | Ingest scrubbed runtime/crash error record | `errorCode`, `message`, `stack`, `route`, `version`, `correlationId` | `errorId`, `fingerprint`, `isDuplicate` | Batch/rate-limited; never fail caller UI on telemetry error |
| `GET` | `/errors/list` | Remote / Bearer | Query grouped application errors | `status?`, `errorCode?`, `cursor?` | `items[]`, `nextCursor` | Scrubbed payloads only |
| `GET` | `/errors/{errorId}` | Remote / Bearer | Inspect single error occurrences & context | *(none)* | `error`, `occurrences[]` | `404` if missing |
| `PATCH` | `/errors/{errorId}/resolve` | Remote / Bearer | Mark error fingerprint resolved/ignored | `status`, `note?` | `errorId`, `status` | Idempotent |
| `GET` / `POST` | `/releases` | Remote / Bearer | List or publish release metadata records | `version`, `channel`, `notes`, `artifacts[]` | `releases[]` / created `release` | `POST` requires publisher role |
| `GET` | `/releases/latest` | Remote / Public or Bearer | Fetch latest version pointer for update checks | `channel?`, `platform?` | `version`, `publishedAt`, `downloadUrl`, `sha256` | Short cache TTL |
| `POST` / `GET` | `/benchmarks` (`/benchmarks/submit`) | Remote / Bearer | Record or query performance benchmark runs | `suite`, `metric`, `value`, `unit`, `environment` | `runId` / `items[]` | Reject NaN/Inf (`422`) |
| `POST` / `GET` / `DELETE` | `/ephemeral/shares` (`/ephemeral/{token}`) | Remote / Bearer (GET by token) | Create/read/revoke time-limited share links | `issueId`, `ttlSeconds`, `isDownloadAllowed` | `shareUrl`, `expiresAt` (never expose raw token after create list) | Auto-expire strictly server-side (`410` after expiry) |
| `POST` / `GET` | `/image-bundles/upload` (`/{bundleId}`) | Remote / Bearer | Upload/fetch auxiliary multi-image comparison bundles | `bundleId?`, `files[]`, `sha256s[]`, `label?` | `bundleId`, `storedCount`, `dedupedCount` | Reuse SHA-256 dedup & atomic temp+rename |
| `POST` / `GET` | `/agent/poll` | Remote / Bearer | Heartbeat and fetch queued companion/automation jobs | `agentId`, `capabilities[]`, `waitSeconds?` | `jobs[]`, `nextPollSeconds` | Long-poll capped (e.g., `<= 25s`); clean shutdown on cancel |

---

## 5. Parallel Chunked Upload, Retry & Race-Safety Rules

### 5.1 Numeric Contract

| Parameter | Required Default | Notes |
| :--- | :---: | :--- |
| **Chunked Upload Threshold** | `1,000,000` bytes | `< 1,000,000` -> `POST /upload-zip`; `>= 1,000,000` -> parallel chunks |
| **Chunk Size** | `524,288` bytes (`512 KB`) | Final chunk is `1 .. 524,288` bytes |
| **Parallel Workers** | `4` concurrent | Bounded semaphore per job; never spawn unbounded goroutines/tasks |
| **Per-Chunk Checksum** | SHA-256 (lowercase hex) | Verified by server before writing final chunk slot |
| **Retryable HTTP Statuses** | `{422, 429, 500, 502, 503, 504}` | Plus transient network timeout / connection reset |
| **Non-Retryable HTTP Statuses** | `{400, 404, 409, 413, 415}` | Exception: `404` on short route triggers fallback once |
| **Backoff Formula** | `0.4 * (2 ^ attempt)` seconds | `attempt = 0, 1, 2` -> `0.4s`, `0.8s`, `1.6s` (+ `0..20%` jitter); default max `3` retries |
| **`429 Retry-After` Clamp** | `[0.5, 30.0]` seconds | Parse integer delta or HTTP-date; clamp so UI never freezes |
| **Threadpool Offload** | Mandatory | Offload ZIP build, SHA-256 hashing, and sync `POST /upload-zip` |

### 5.2 Race-Safe Directory Creation & Atomic File Writes

When `4` workers upload chunks concurrently for the same `uploadId`, two workers frequently hit `mkdir` at the same microsecond. Implement both patterns below identically on every server language:

```text
FUNCTION ensureDirectoryRaceSafe(dirPath):
    IF isDirectory(dirPath):
        RETURN
    TRY:
        mkdir(dirPath, recursive = true, mode = 0o750)
    CATCH anyError:
        // Mandatory on runtimes that cache stat results (e.g., clearstatcache() in PHP)
        clearRuntimeStatCache(dirPath)
        IF isDirectory(dirPath):
            RETURN
        THROW anyError

FUNCTION writeFileAtomically(targetPath, bytes, workerId):
    ensureDirectoryRaceSafe(parentDir(targetPath))
    tmpPath = targetPath + ".tmp." + workerId + "." + randomHex(6)
    writeAll(tmpPath, bytes)
    fsyncIfSupported(tmpPath)
    renameAtomic(tmpPath, targetPath) // overwrites cleanly; readers never see partial bytes
```

### 5.3 Worker Loop, Retry Backoff & `429` Clamping

```text
FUNCTION uploadWithRetry(sendFn, maxRetries = 3):
    FOR attempt = 0 TO maxRetries:
        resp = sendFn()
        IF resp.status >= 200 AND resp.status < 300:
            RETURN resp
        IF resp.status == 401 AND NOT hasRetriedAuth:
            hasRetriedAuth = true
            IF refreshTokenOnce():
                CONTINUE
            RETURN pauseJobAuth("TOKEN_REFRESH_FAILED")
        IF resp.status == 403 AND isSurfaceRestrictedCode(resp) AND NOT hasRetriedSurface:
            hasRetriedSurface = true
            IF acquireAppScopedTokenOnce():
                CONTINUE
            RETURN pauseJobAuth("SURFACE_RESTRICTED")
        IF resp.status NOT IN {422, 429, 500, 502, 503, 504}:
            RETURN failJob(resp)
        IF attempt == maxRetries:
            RETURN failJob(resp)

        delaySec = 0.4 * (2 ** attempt)
        IF resp.status == 429 AND resp.headers["Retry-After"] exists:
            parsed = parseRetryAfterSeconds(resp.headers["Retry-After"])
            delaySec = CLAMP(parsed, 0.5, 30.0)
        ELSE:
            delaySec = delaySec * (1.0 + randomFloat(0.0, 0.2))
        sleepInterruptible(delaySec, cancelToken)
```

### 5.4 Event-Loop Protection (Threadpool Offload)

- On async servers/bridges (e.g., asyncio, Node.js event loop, UI main thread), **never** run ZIP compression, large-file SHA-256 hashing, or blocking HTTP `upload-zip` calls directly on the event loop.
- Dispatch those operations to a bounded worker threadpool/executor so `GET /uploads/active`, `GET /uploads/{jobId}/log`, `POST /uploads/{jobId}/cancel`, and HUD status polling always respond in `< 50 ms`.

### 5.5 Structured Credential-Scrubbed Diagnostic JSON Schema

```json
{
  "jobId": "job-4c8d1e",
  "sessionId": "ses-01j9k2m3",
  "correlationId": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
  "state": "failed",
  "routeStyle": "short",
  "attempt": 3,
  "httpStatus": 503,
  "bytesSent": 1572864,
  "bytesTotal": 2621440,
  "chunksCompleted": 3,
  "chunksTotal": 5,
  "durationMs": 4820,
  "errorCode": "REMOTE_UNAVAILABLE",
  "errorSummary": "Remote Telemetry Server returned 503 after 3 retries",
  "isRetryable": true,
  "isScrubbed": true,
  "events": [
    {
      "timestamp": "2026-12-30T17:30:01.104Z",
      "phase": "verify",
      "level": "info",
      "message": "Manifest truth gate passed (6/6 PNG verified, 0 missing)"
    },
    {
      "timestamp": "2026-12-30T17:30:05.924Z",
      "phase": "upload",
      "level": "error",
      "message": "Chunk 4/5 failed status=503 headerAuth=[REDACTED] user=al***@example.org"
    }
  ]
}
```

---

## 6. Send-to-Server End-to-End Walkthrough (Step 1 -> Step 10)

| Step | Actor | Action |
| :---: | :--- | :--- |
| **1** | Client HUD | Operator clicks Stop or Send (`✓`). HUD awaits `captureBarrier.flushAll()`. |
| **2** | Client HUD | HUD computes SHA-256 on raw PNGs, deduplicates blobs, validates `manifest.json` counts. |
| **3** | Client HUD -> Bridge | HUD calls `POST /bugs/next-sequence` (or reads cached ID) to finalize `<INITIALS>-NNN` via `max(local, server) + 1`. |
| **4** | Client HUD -> Bridge | HUD posts full scrubbed session payload to `POST /save-local`; bridge writes atomically. |
| **5** | Client HUD -> Bridge | HUD triggers `POST /sessions/{sessionId}/push`; bridge creates `jobId`, returns `202` immediately. |
| **6** | Bridge (Threadpool) | Bridge builds `.zip`, computes total SHA-256, checks size (`< 1,000,000` -> `/upload-zip`, else `512 KB` chunks). |
| **7** | Bridge -> Server | `4` workers upload chunks to `POST /upload-chunk` (short route; `404` falls back once to compound route). |
| **8** | Server | Server ensures dir race-safely, verifies SHA-256, writes chunk atomically (`.tmp` + rename). |
| **9** | Bridge -> Server | Bridge calls `POST /upload-complete` with total SHA-256; server merges archive and returns `issueId`. |
| **10** | Bridge -> HUD | Bridge marks local session `synced` with `issueId`, emits flat diagnostics summary, and HUD shows single-icon `Synced`. |

### (a) Next-Sequence Sync (`POST /bugs/next-sequence`)

Request:

```json
{
  "userKey": "usr-98a4f2",
  "category": "ui_glitch",
  "initials": "JS",
  "clientLastSequence": 42,
  "isSyncOnly": false
}
```

Response (`200 OK`):

```json
{
  "status": "ok",
  "message": "Sequence allocated atomically",
  "data": {
    "serverLastBefore": 40,
    "clientLastSeen": 42,
    "winner": 42,
    "allocatedSequence": 43,
    "lastSequenceNumber": 43,
    "formattedId": "JS-043",
    "isSyncOnly": false
  },
  "errors": []
}
```

For silent reconnect reconciliation, send the exact same payload with `"isSyncOnly": true`; the server advances `LastSequenceNumber` to `winner` without incrementing and returns `"allocatedSequence": 0`.

### (b) Session Save (`POST /save-local`)

Request:

```json
{
  "sessionId": "ses-01j9k2m3",
  "sequenceId": "JS-043",
  "title": "Checkout Button Misalignment",
  "category": "ui_glitch",
  "route": "/checkout/payment",
  "steps": [
    {
      "stepIndex": 1,
      "action": "click",
      "targetSelector": "button[data-action='pay']",
      "timestamp": "2026-12-30T17:29:40.012Z",
      "screenshotSha256": "9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08"
    }
  ],
  "manifest": {
    "expectedScreenshots": 1,
    "persistedScreenshots": 1,
    "missingScreenshots": 0,
    "dedupedScreenshots": 0,
    "totalSteps": 1,
    "captureMode": "viewport",
    "hasMediaMismatch": false,
    "isScrubbed": true
  }
}
```

Response (`200 OK`):

```json
{
  "status": "ok",
  "message": "Session saved locally",
  "data": {
    "sessionId": "ses-01j9k2m3",
    "sequenceId": "JS-043",
    "persistedScreenshots": 1,
    "missingScreenshots": 0,
    "hasMediaMismatch": false,
    "bundleSizeBytes": 2621440
  },
  "errors": []
}
```

### (c) Chunk Upload (`POST /upload-chunk`)

Request (`multipart/form-data` fields; `chunk` contains `524,288` binary bytes):

```json
{
  "uploadId": "upl-7a91c0",
  "sessionId": "ses-01j9k2m3",
  "chunkIndex": 0,
  "totalChunks": 5,
  "totalBytes": 2621440,
  "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
}
```

Response (`200 OK`):

```json
{
  "status": "ok",
  "message": "Chunk 1 of 5 verified",
  "data": {
    "uploadId": "upl-7a91c0",
    "chunkIndex": 0,
    "receivedChunks": 1,
    "isDuplicate": false
  },
  "errors": []
}
```

### (d) Upload Complete (`POST /upload-complete`)

Request:

```json
{
  "uploadId": "upl-7a91c0",
  "sessionId": "ses-01j9k2m3",
  "totalChunks": 5,
  "totalSha256": "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824",
  "metadata": {
    "sequenceId": "JS-043",
    "title": "Checkout Button Misalignment",
    "category": "ui_glitch",
    "route": "/checkout/payment"
  }
}
```

Response (`200 OK`):

```json
{
  "status": "ok",
  "message": "Issue synced",
  "data": {
    "issueId": "ISS-1043",
    "sequenceId": "JS-043",
    "status": "open",
    "bytesTotal": 2621440,
    "verifiedSha256": "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"
  },
  "errors": []
}
```

### (e) Failure Diagnostics Trace (`GET /uploads/{jobId}/log`)

Response (`200 OK` when paused after auth expiry):

```json
{
  "status": "ok",
  "message": "Scrubbed diagnostics trace loaded",
  "data": {
    "job": {
      "jobId": "job-4c8d1e",
      "sessionId": "ses-01j9k2m3",
      "correlationId": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
      "state": "auth_paused",
      "routeStyle": "compound",
      "httpStatus": 401,
      "bytesSent": 1048576,
      "bytesTotal": 2621440,
      "chunksCompleted": 2,
      "chunksTotal": 5,
      "durationMs": 1940,
      "isScrubbed": true
    },
    "events": [
      {
        "timestamp": "2026-12-30T17:30:01.002Z",
        "phase": "route",
        "level": "info",
        "message": "Short route returned 404; fell back once to compound route"
      },
      {
        "timestamp": "2026-12-30T17:30:02.942Z",
        "phase": "auth",
        "level": "warn",
        "message": "Refresh failed for user al***@example.org; job paused and queued for auto-resume"
      }
    ],
    "traceLines": [
      "[17:30:01.002] INFO  route.fallback from=short to=compound reason=404",
      "[17:30:02.118] INFO  upload.chunk idx=1/5 status=200 sha256=ok",
      "[17:30:02.942] WARN  auth.paused token=[REDACTED] action=sign_in_to_resume"
    ],
    "isScrubbed": true
  },
  "errors": []
}
```

### (f) Inline Rename & Category Update

Rename request (`PATCH /sessions/ses-01j9k2m3/title`):

```json
{
  "title": "Payment Submit Button Clipped on Narrow Viewport"
}
```

Rename response (`200 OK`):

```json
{
  "status": "ok",
  "message": "Session title updated",
  "data": {
    "sessionId": "ses-01j9k2m3",
    "title": "Payment Submit Button Clipped on Narrow Viewport",
    "slug": "payment-submit-button-clipped-on-narrow-viewport",
    "updatedAt": "2026-12-30T17:31:10.000Z"
  },
  "errors": []
}
```

Category request (`PATCH /sessions/ses-01j9k2m3/category`):

```json
{
  "category": "crash_or_error"
}
```

Category response (`200 OK`):

```json
{
  "status": "ok",
  "message": "Session category updated",
  "data": {
    "sessionId": "ses-01j9k2m3",
    "category": "crash_or_error",
    "categoryLabel": "Crash or Error",
    "updatedAt": "2026-12-30T17:31:14.000Z"
  },
  "errors": []
}
```

---

## 7. Low-Tier AI Implementation Checklist (15 Binary Gates)

Answer **Yes** or **No** for every gate before marking an implementation complete:

| # | Gate | Yes / No |
| :---: | :--- | :---: |
| **1** | Does the client perform single-retry bearer refresh on `401`, single-retry on surface-restricted `403` app-only codes, and single `404` fallback from `/<SCOPE_ID>/...` to `/<COMPANY>/<PRODUCT>/...`? | `[ ]` |
| **2** | Does the Local Companion Bridge bind strictly to `127.0.0.1`, validate `Host` and `Origin`, reject non-loopback requests with `403`, and enforce `X-Bridge-CSRF` on mutations? | `[ ]` |
| **3** | Do all JSON endpoints return `{ status, message, data, errors }` and echo `X-Correlation-Id` end-to-end? | `[ ]` |
| **4** | Are passwords, JWTs, API keys, cookies, Authorization headers, query secrets, raw base64 blobs, and email prefixes (`al***@domain`) scrubbed before storage, logs, ZIPs, and diagnostics copy? | `[ ]` |
| **5** | Do uploads switch to parallel chunking at `>= 1,000,000` bytes using `512 KB` chunks, `4` concurrent workers, and server-verified per-chunk SHA-256 digests? | `[ ]` |
| **6** | Are all chunk/session file writes atomic (`.tmp.<worker>.<rand>` + `rename`) and are all concurrent `mkdir` calls race-safe (with stat-cache clear / `isDirectory` re-check)? | `[ ]` |
| **7** | Are retries limited to `{422, 429, 500, 502, 503, 504}` with `0.4 * 2^attempt`s backoff and `429 Retry-After` clamped to `[0.5, 30.0]` seconds? | `[ ]` |
| **8** | Are ZIP build, SHA-256 hashing, and sync `/upload-zip` calls offloaded to a background threadpool so progress/log endpoints never stall? | `[ ]` |
| **9** | Does sequence allocation compute `max(local, server) + 1` per `(UserKey, ProductScope, Category)` transactionally online, increment provisionally offline, and reconcile via `isSyncOnly: true` on reconnect? | `[ ]` |
| **10** | Are zero raw underscore slugs (`ui_glitch`, `foo_bar`, etc.) visible anywhere in UI tables, filters, dropdowns, badges, or human emails, preserving uppercase acronyms (`UI`, `API`, `QR`, `OCR`)? | `[ ]` |
| **11** | Is the Upload Logger / Diagnostics modal flat (`rounded-[2px]` outer, Top Title Header Band, flush `gap-px` metadata strip, `rounded-none` monospace well, `h-1.5` flat progress bar, pinned footer)? | `[ ]` |
| **12** | Does inline double-click editing work for title (`opacity-50` pencil, `Enter`/`blur` save, `Escape` stop-propagation cancel, `onMouseDown` `preventDefault`) and category (`onChange` save, guarded cancel/blur while `isSaving` is `true`)? | `[ ]` |
| **13** | Does the Send button show a single checkmark icon and are zero icon + text-glyph duplicates (`<Check /> Sent ✓`) present anywhere? | `[ ]` |
| **14** | Are the floating HUD and minimized upload bar tagged with `data-recorder-ui="true"`, `data-audit-ignore="true"`, and `data-toast-obstacle`, maintaining `16px` toast clearance and calling `CaptureBarrier.flushAll()` before seal? | `[ ]` |
| **15** | Does `auth_paused` preserve all local recordings, show calm amber sign-in guidance, and auto-resume queued jobs in FIFO order once authentication succeeds? | `[ ]` |
