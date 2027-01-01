---
name: agm-loop-planner-supervisor
description: >-
  Coordinate root planner supervision over an executor IDE instance using AGM
  Loop Engineering: consult past history intelligence, back up active plans,
  dispatch compact @[path] goal runs, pause and poll safely without canceling
  running prompts, inspect lock traces, enforce clean Markdown verdict cards,
  and trigger bounded redesign-rerun deltas.
---

# AGM Loop Planner Supervisor (`agm-loop-planner-supervisor`)

Use this skill when a planner instance (for example `3-1881`) delegates a multi-wave spec to an executor instance (for example `default-copy-5514`), consults past loop/plan history before deciding, pauses to observe progress, inspects lock traces, verifies outputs with clean Markdown verdicts, and triggers redesign-rerun deltas on failure.

## 1. Non-Negotiable Safety Rules
1. **Zero Running-Prompt Cancellation:** Never cancel active user or AI prompts (`cancel_running_first: false`). `cancel_running_prompt_audited` (`agm stop-running` / `agm_stop_running_prompt`) is strictly reserved for explicit authorized stops with mandatory `reason`, `actorOrigin`, and triple-sink audit trail (`prompt_dispatch_audit.db`, `logs/chat_cancellations.jsonl`, `app.log`).
2. **Non-Forced Test Gates:** Never pass `--force` to `agm test`. Treat `"status": "deferred_queued_prompts"` as a clean paused state.
3. **Weighted Markdown Verdicts (NO Raw Sentinel Walls):** Always render properly weighted Markdown verdicts (`## Audit Verdict — <STATUS>` with canonical statuses `PASS`, `READY_FOR_PLANNER_AUDIT`, `CONTINUE`, `FAIL`; displayed in headings as `PASS | READY FOR PLANNER AUDIT | CONTINUE | FAIL`), followed by:
   - Compact KPI table (`| Version | Commit | CI Gate | Waves Completed | Known Gaps |`)
   - `### Executive Summary`
   - `### Verification & Test Gates`
   - `### Visual QA & Screenshots`
   - `### Known Gaps & Caveats` (amber callout `> **Caveats (N):**`)
   - Hidden machine JSON strictly inside `<!-- agm:loop-verdict-json ... -->`. Never dump visible fenced `<<<LOOP_VERDICT_JSON>>>` blocks.
   - Normalize raw verdict output via `agm loop format-verdict --stdin|--text <raw> [--json]`.
4. **Task-First Line-1 Headline & Triple-Source Combine:** Lead every delegated/combined/merged prompt with `<Concise Task Headline> — [AGM Automation]` (routing metadata inside `<!-- agm:automation-meta ... -->`). When combining prompts, use `--combine-all` (`combineMode: "runningQueuedCurrent"`) to merge ALL active Running + ALL Queued/Enqueued + Current prompt + deduplicated turn-owned Images & Files without losing the running prompt.
5. **Configurable Agent Parallelism & No LF Checks:** Include `--max-agents`, `--parallel-read-hands`, `--parallel-work-hands` (inheriting Settings defaults `4`/`4`/`3` when omitted). Never run LF/CRLF verification checks (`.gitattributes` handles line endings silently).
6. **Strictly Repo-Relative Paths:** Every plan, delta, and instruction file uses relative paths (skip all LF/CRLF verification checks).
7. **Backup First & Bounded Rounds:** Snapshot active plans before major waves and cap remediation loops (`--max-redesign-rounds 3`).
8. **Two-Way Completion Contract (Push + 5-Source Self-Ferry Pull + Zero-Inherit Detach):**
   - **Zero-Inherit Detach:** `ProcessCommand::spawn_raw()` guards detached IDE launches with `StdioNoInheritGuard` (clears Windows `HANDLE_FLAG_INHERIT` during spawn so child GUI/Chromium pipes never hang caller shells), restores host env vars on default instances, and flushes `stdout`/`stderr` on CLI exit.
   - **Way 1 — Explicit Push Callback:** Executors report completion explicitly via `agm loop supervise-complete <sessionId> [--status ready_for_audit|passed|failed] [--summary "<text>"] [--json]` or `agm orchestrate complete --instance <id> --repo <path> --status completed --summary "<text>"` (persisted in `task_completion_signals.db`, updating `LoopSupervisorSessions`, `PevRuns`, and `active_prompts`).
   - **Way 2 — 5-Source Live Ferry Probe:** Planner/waiters probe the target instance via `agm orchestrate check-status --instance <id> --repo <path> [--conversation <id>] [--prompt-id <id>] [--session <id>] [--pev-run <id>] [--baseline-turns <N>] [--no-reconcile] [--json]` (alias `ferry-status`), checking: (1) explicit receipts, (2) isolated instance + host `transcript_full.jsonl` (fixed trailing-tool tail parse), (3) live CDP & process liveness, (4) `repo_prompts.db` (`runningCount`/`queuedCount`) + `loop_root.db`, and (5) defensive stale-row auto-reconciliation when transcript is completed and CDP is idle.
9. **Single-Pass? Use `agm pev` or `agm handoff`:** For single structured `Plan -> Execute -> Verify` pipelines, prefer `.agents/skills/agm-pev-pipeline/skill.md`; for standalone A->B or `Main -> Execute -> Main/Custom Verifier` round-trips, prefer `.agents/skills/agm-cross-instance-handoff/skill.md`.
10. **Verifier Routing & Unified Flag/JSON/Markdown Parity (Plan 890):**
   - `VerifyGate` now routes to `resolved_verifier` (`--verifier <id>` / `--return-to <id>`, falling back to `planner_instance_id` with `planner_model`) instead of grouping `VerifyGate` onto `executor_instance_id`, and adds `LoopEdgeKindType::LoopBackOnFail` (`VerifyGate -> Execute`) to bounce gaps back automatically.
   - `agm loop plan-run` and `agm loop supervise-start` accept `--json-input '<json>'`, `--json-file <path>`, and `--stdin-json` (CLI flags override JSON fields), plus `--format md|json` for Weighted Markdown output.
11. **Fuzzy Project Prefix & Compact Triple-Source Combine (Plan 891):**
   - `agm loop plan-run` and `agm loop rerun` accept `--project <path|name|prefix>` (alias for `--repo`), `--combine-all`, and `--compact-combine` to resolve projects by exact path, exact basename, or unique starting prefix, prefer the active running conversation when omitted, and run compact deduplicated triple-source combine (`isCompact`, `resolvedRepoPath`, `projectMatchKind`, `resolvedConversationId`).
   - Standalone CLI/MCP equivalents: `agm orchestrate compact-combine`, `agm orchestrate merge-rerun --combine-all --compact`, and `agm_compact_combine_prompts` (pre-cancel backup remains mandatory whenever `--cancel-previous` runs).

## 2. Standard 6-Step Supervisor Lifecycle

### Step 1 — Consult Past History & Lock Traces (Decision Engine)
Before designing a new plan or re-running a failed loop, inspect past outcomes so you reuse winning model/instance pairs and avoid recurring failures:
```bash
agm loop history-intel --repo . --limit 20 --json
agm test traces --limit 50 --json
```
*(MCP equivalents: `agm_loop_history_intel`, `agm_test_lock_traces`.)*

### Step 2 — Back Up Active Plans
- Local rollback ref (`git branch -f backup/<tag> HEAD`) + SHA-256 manifest under `.ai-memory/backups/<tag>/backup-manifest.json`, or (after Spec 882 lands):
```bash
agm loop backup-plans --tag <tag> --json
```

### Step 3 — Dispatch to Executor Instance
Use `agm orchestrate delegate-plan` with full repo path so conversation targeting and CDP port isolation are verified:
```bash
agm orchestrate delegate-plan --target-instance default-copy-5514 --target-repo "<repo-path>" --plan-file <rel-instruction.md> --create-loop --json
```
*(Supervisor CLI after Spec 882 lands: `agm loop supervise-start --planner 3-1881 --executor default-copy-5514 --verifier 3-1881 --repo . --instruction-file <rel-instruction.md> --max-redesign-rounds 3 --poll-secs 15 --format md --json`.)*

### Step 4 — Pause, Poll & Self-Ferry Execution Status
Never send overlapping prompts while the executor is working:
```bash
agm orchestrate running --instance default-copy-5514 --json
agm orchestrate check-status --instance default-copy-5514 --repo . --session <sessionId> --json
agm loop running --repo . --json
agm loop supervise-await <sessionId> --poll-secs 15 --timeout 1800 --json
# Executor Way 1 callback when finished:
agm loop supervise-complete <sessionId> --status ready_for_audit --summary "<1 line>" --json
```

### Step 5 — Verify Artifacts, Hygiene & Non-Forced E2E Gate
```bash
agm loop supervise-verify <sessionId> --check-files "02-spec/21-app/885-*" --e2e-cmd "agm test" --json
agm loop format-verdict --stdin|--text <raw> [--json]
agm test traces --limit 50 --json
```

### Step 6 — Redesign & Rerun on Any Gap
```bash
agm loop supervise-redesign <sessionId> --reason "<concise RCA>" --delta-file .ai-memory/loop-deltas/<sessionId>-round-2.md --json
```
Loop back to Step 4 until `Passed` or `maxRedesignRounds` is reached (`FailedMaxRounds`).

## 3. MCP Tool Parity
- Supervisor: `agm_loop_backup_plans`, `agm_loop_supervise_start`, `agm_loop_supervise_await`, `agm_loop_supervise_verify`, `agm_loop_supervise_redesign`, `agm_loop_supervise_complete`, `agm_loop_supervise_status`
- Plan Looping / Plan Tweaking: `agm_plan_loop_start`, `agm_plan_loop_audit_round`, `agm_plan_loop_status`, `agm_plan_loop_list`, `agm_plan_loop_dispatch`, `agm_plan_loop_settings`
- UI/UX Self-Refining Loop (`L15`, Plan 896): `agm_uiux_loop_start`, `agm_uiux_loop_audit_round`, `agm_uiux_loop_status`, `agm_uiux_loop_list`, `agm_uiux_loop_template`
- Audited Stop & Live Run Verifier (Plan 896): `agm_stop_running_prompt`, `agm_confirm_running`
- Orchestrate Completion & Ferry: `agm_orchestrate_complete`, `agm_orchestrate_check_status`
- History & Diagnostics: `agm_loop_history_intel`, `agm_test_lock_traces`

All JSON inputs and outputs use strict lower `camelCase`. Never log raw license keys, passwords, or JWTs.

## 4. Plan Looping & 6-Dimension Low-Tier Readiness Rubric (Plan 895)

Before dispatching a multi-wave plan to an executor, run the bounded **Plan Loop** (`agm loop plan-loop` / alias `agm loop plan-tweak`) to score and harden the plan against a 100-point rubric:

| Dimension Key | Max Points | Audit Focus |
| :--- | :---: | :--- |
| `groundedCitations` | 20 | Verified file paths, symbols, line ranges, and spec references with zero hallucinated APIs. |
| `lowTierClarity` | 20 | Unambiguous, step-by-step instructions executable by low-tier models without guesswork. |
| `codingGuidelineHygiene` | 15 | Repository naming, modularity, error-visibility, and repo-relative path compliance. |
| `edgeCasesAndRca` | 15 | Failure modes, rollback/fallback paths, concurrency guards, and grounded root-cause checks. |
| `testAndVerifySpec` | 15 | Dedicated test files, concrete acceptance assertions, and non-forced `agm test` verification. |
| `uiUxAndRelease` | 15 | Design-token alignment, CLI/UI/MCP parity, and release/doc synchronization where applicable. |
| **Total** | **100** | Threshold defaults to **98%** (`defaultPlanConfidenceTargetPercent = 98`). |

### Default 2-Round Plan Loop Lifecycle
`Draft -> Audit -> Fix -> Re-Audit -> >=98% -> Auto-QE FIFO Dispatch`

- **Global Defaults:** `defaultPlanLoopRounds = 2`, `defaultPlanConfidenceTargetPercent = 98`, `isPlanLoopAutoSendEnabled = true`, `isPlanLoopStrictConfidenceGate = true`.
- **Override Flags:** `--plan-loops <N>`, `--min-confidence <0-100>`, `--plan-auto-send`, `--plan-strict-gate`.
- **Non-Cancelling FIFO Dispatch:** When confidence meets or exceeds the target (default `>=98%`) and auto-send is enabled, dispatch proceeds via Auto-QE FIFO ordering with `cancel_running_first: false` so running user or AI prompts are never cancelled.
- **Strict-Gate Pause (`pausedBelowTarget`):** When `isPlanLoopStrictConfidenceGate = true` and the plan remains below the confidence target after the configured rounds, the loop pauses with status `pausedBelowTarget` and withholds automatic dispatch until remediated or explicitly overridden.

## 5. AGM UI/UX Self-Refining Loop (`L15`) & 8-Defect Rubric (Plan 896)

Run `agm loop uiux` (`UIUX-XXXX` sessions in Split-DB `UiUxLoopSessions` / `UiUxLoopRounds`, preset `L15` / `LoopPatternKindType::AgmUiUxSelfRefiningLoop`) to iteratively refine UI/UX across any language or stack (`RootGoal -> UiUxDesign -> Execute -> UiUxVerify -> VerifyGate -> LoopBackOnFail`) until total score reaches `>= 98%` (`defaultUiuxLoopRounds = 3`, `defaultUiuxConfidenceTargetPercent = 98`).

### 8-Defect AGM UI/UX Self-Refining Loop Rubric (100 pts)

| Rubric Field (`camelCase`) | Max Points | Defect Gate & Audit Focus |
| :--- | :---: | :--- |
| `whiteAndThemeParity` | 15 | No white-on-white or dark-on-dark flash; full light and dark theme parity. |
| `panningAndOverflow` | 15 | Zero horizontal overflow; clean panning and scroll containers at target viewports. |
| `tooltipsAndZIndex` | 15 | No clipped or obscured tooltips; clean portal and overlay `z-index` layering. |
| `notificationsAndOverlays` | 10 | Non-overlapping toasts, banners, drawers, and modal layers. |
| `compactnessAndButtonDiscipline` | 15 | Concise copy, no verbose bloat, grouped segmented capsules, no redundant buttons. |
| `colorRestraintAndHierarchy` | 10 | Restrained semantic color tokens and clear visual depth hierarchy. |
| `playwrightLiveVerification` | 10 | Live Playwright visual gate executed in the target stack (`{{playwright_cmd}}`). |
| `codingGuidelineAndAccessibility` | 10 | Modular components (`.tsx <= 100L`), WCAG contrast, ARIA labels, zero console errors. |
| **Total** | **100** | Default target: **`>= 98%`** (clamped `70..=100`; editable Prefix/Suffix templates). |

### Embedded GitMap UI/UX Skills (Default Suffix Template)
The modifiable `uiux_loop_suffix_template` embeds all 5 repo-relative UI/UX skills by default (plus template tokens `{{language_or_stack}}`, `{{target_url}}`, `{{playwright_cmd}}`, `{{min_confidence}}`, `{{round}}`, `{{max_rounds}}`, `{{previous_findings}}`):
- `.agents/skills/gitmap-playwright-visual-gates/skill.md`
- `.agents/skills/gitmap-obsidian-glossy-ui/skill.md`
- `.agents/skills/input-hover-strict-avoid/skill.md`
- `.agents/skills/small-card-groups-and-completion/skill.md`
- `.agents/skills/ui-floor-hover-and-design-logger/skill.md`

Customize defaults via `agm loop uiux template get|set|reset`, `agm_uiux_loop_template`, or `src/components/settings/UiUxLoopTemplateCard.tsx`; inspect proportional 8-bar scores in `src/components/loop-engineering/LoopUiUxRubricCard.tsx`.

### Cross-OS Taskbar Focus Coloring (Defensive, Non-Stealing)
Every confirmed cross-instance send in `send_execution.rs`, `pev_roundtrip.rs`, `runner_dispatch.rs`, and `plan_loop_engine.rs` calls `trigger_sent_instance_taskbar_attention_async` on a background thread without stealing keyboard focus:
- **Windows (`taskbar_attention_win.rs`):** Uses `FLASHW_ALL | FLASHW_TIMERNOFG`, checks `FlashWindowEx` return `BOOL` and `GetLastError()`, falls back to `FlashWindow(hwnd, 1)`, and returns `Failed` with Win32 error code if both fail.
- **Ubuntu / Linux (`taskbar_attention_linux.rs`):** Captures spawn errors and trimmed stderr (`Result<String, String>`) across the fallback ladder `wmctrl -i -r <wid> -b add,demands_attention` -> `xdotool set_window --urgency 1 <wid>` -> Wayland non-stealing `notify-send --urgency=low "AGM" "Instruction sent to <repo>"` (logs `WaylandRestricted` when blocked).
- **macOS (`taskbar_attention_unix.rs`):** Attempts bounded non-stealing `osascript -e 'display notification ...'` ping and honestly logs `MacOsDockUnsupported` (AppKit forbids external Dock bounce) alongside stderr/notification status.
- **Universal Defensive Guard (`taskbar_attention.rs`):** Wraps the spawned thread in `std::panic::catch_unwind` and routes any panic, `Failed`, `WindowNotFound`, `WaylandRestricted`, or `MacOsDockUnsupported` outcome via `record_ignored_with_vars` with `{ os, instanceId, pids, repoPath, outcome, detail }` into `errors.db` / `app.log`.

### Live Verification After Dispatch
After dispatching a goal, confirm genuine live execution across PID/CDP, `repo_prompts.db`, CDP `/json/list`, and `transcript_full.jsonl`/`.db-wal` with:
```bash
agm confirm-running <goal-id|slug|alias|filepath> <instance#number|slug> -p <projectPath> --json
```
*(MCP: `agm_confirm_running`; exits `0` for `RunningConfirmed` / `Completed` or `QueuedPending` with `--allow-queued`, `1` otherwise.)*
