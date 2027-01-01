---
name: agm-orchestrator-mcp-cli
description: >-
  Connect AI agents to AGM's built-in 100-tool Loop Engineering, Orchestration,
  Planner Supervisor, Running-Prompt Combine, and Bug Reporting API MCP server
  and terminal CLI (`agm orchestrate`, `agm loop`, `agm mcp`, `agm bugapi`,
  `agm license`, `agm image`, `agm prompt-share`) using strict lowerCamelCase JSON.
---

# AGM Orchestrator MCP & CLI (`agm-orchestrator-mcp-cli`)

## JSON Contract
- **Strict `lowerCamelCase`** across every `CliEnvelope`, CLI `--json` output, and MCP tool response/schema (`toolCount`, `instanceId`, `repoPath`, `runningPrompts`, `isSameConversationRunning`, `isDryRun`, etc.).
- MCP handlers accept both `lowerCamelCase` and legacy `snake_case` input keys for compatibility.

## Key CLI Commands
- `agm mcp tools --json` — list all **100** built-in MCP tools.
- `agm mcp context [--instance <id>] [--no-chats] [--include-health] --json` — live instances (with per-instance `screenHealth`), `daemonStatus`, projects, running prompts, chats, sessions & queue.
- `agm instances health-check|health|inspect-health [id|#N] [--instance <id|#N>|--all] [--heal] [--switch-on-login] [--switch-on-loading-timeout] [--timeout-secs <N>] [--dry-run] [--include-brain-bloat] [--force] [--json]` — fast (`<2s` default) login/loading/blank screen probe, daemon liveness banner, running projects & guarded recovery/switch (`#N` selector, `brain/` scan opt-in).
- `agm mcp install-agy [--instance <id> | --all] [--dry-run] [--json]` — atomic `mcp_config.json` merge with `.json.bak` backup.
- `agm orchestrate running [--instance <id>] [--repo <path>] [--conversation <id>] --json` — live running/queued prompts grouped by project & conversation.
- `agm orchestrate complete|done|finish --instance <id> --repo <path> [--conversation <id>] [--prompt-id <id>] [--session <id>] [--pev-run <id>] [--status completed|ready_for_audit|failed|cancelled] [--exit-code 0] [--summary "<text>"] [--json]` — Way 1 explicit push callback into `task_completion_signals.db`, reconciling matching PEV/supervisor/prompt rows.
- `agm orchestrate check-status|ferry-status --instance <id> --repo <path> [--conversation <id>] [--prompt-id <id>] [--session <id>] [--pev-run <id>] [--baseline-turns <N>] [--no-reconcile] [--json]` — Way 2 5-source live ferry probe (receipts, instance + host transcripts, live CDP/process liveness, `repo_prompts.db`/`loop_root.db`, stale-row reconciliation).
- `agm orchestrate send --instance <id> --repo <path> --prompt <text> [--conversation <id>] [--mode enqueue|combine|sendIfIdle] [--combine] [--image <path>]... [--file <path>]... [--upload-images] [--dry-run] --json`
- `agm orchestrate compact-combine --instance <id> --project <path|name|prefix> --prompt "<new>" [--conversation <id>] [--file <p>]... [--image <p>]... [--cancel-previous] [--dispatch-policy merge-cancel-rerun|merge-keep] [--dry-run] [--json]` — fuzzy project prefix + running-first conversation + compact deduplicated triple-source combine (also via `agm orchestrate merge-rerun --combine-all --compact`).
- `agm orchestrate relay --to-instance <id> --to-repo <path> --message <text> [--image <path>]... [--file <path>]... [--dry-run] --json`
- `agm pev complete <runId> [--stage plan|execute|verify] [--status completed|failed|cancelled] [--exit-code 0] [--summary "<text>"] [--json]` — Way 1 explicit PEV completion receipt & waiter wakeup.
- `agm handoff|ho send | pull-output | plan-and-send | roundtrip | status | wait | complete | history | help` — standalone cross-instance handoff & bounded round-trip with `--json-input`/`--json-file`/`--stdin-json` and `--format md|json` (see `.agents/skills/agm-cross-instance-handoff/skill.md`).
- `agm loop ls | running | patterns | show | snapshot | report | terminal | format-verdict`
- `agm loop format-verdict --stdin|--text <raw> [--json]` — format raw verdict output into Weighted Markdown with hidden JSON comment.
- `agm loop backup-plans | supervise-start | supervise-await | supervise-verify | supervise-redesign | supervise-complete | supervise-status`
- `agm loop supervise-complete <sessionId> [--status ready_for_audit|passed|failed] [--summary "<text>"] [--json]` — Way 1 explicit supervisor completion callback.
- `agm loop plan-loop|plan-tweak start | audit | prompt | status | list | dispatch` — multi-round Plan Looping / Plan Tweaking (`--plan-loops`, `--min-confidence`, `--plan-auto-send`, `--plan-strict-gate`).
- `agm loop uiux start | audit | prompt | status | list | template` — AGM UI/UX Self-Refining Loop (`L15`, 8-defect 100pt rubric, Playwright visual gates, 5 embedded GitMap UI/UX skills, editable Prefix/Suffix templates).
- `agm stop-running|stop-prompt --instance <id|#> [--project <path>] [--conversation <id>] --reason "<why>" [--actor <humanCli|aiAgentCli|mcpTool>] [--triggered-by <who>] [--dry-run] [--json]` — explicit audited stop with mandatory `reason`, `actorOrigin`, bounded `Backtrace`, and triple-sink audit trail.
- `agm confirm-running|confirm-run|verify-running <goal-id|slug|alias|filepath> <instance#number|slug> [-project|-p|--project <projectPath>] [--wait-secs <N>] [--allow-queued] [--json]` — 4-source live run verifier returning `ConfirmRunningStateType` and exit codes `0`/`1`.
- `agm license status | activate | deactivate | entitlements`
- `agm bugapi status | bootstrap | refresh | report-bug | report-error | list-bugs`
- `agm image upload | list | stats`
- `agm prompt-share create | get`

## Cross-Instance Handoff MCP Tools (7 Added in Plan 890)
- `agm_handoff_send` — direct A->B handoff dispatch.
- `agm_handoff_pull_output` — extract `instruction|plan|verdict|full` from a source instance.
- `agm_handoff_plan_and_send` — extract (optionally plan first) and forward to target instance.
- `agm_handoff_roundtrip` — bounded `Main -> Execute -> Main/Custom Verifier` loop-back (`maxRounds`).
- `agm_handoff_status` — inspect handoff state and hop timeline.
- `agm_handoff_complete` — mark a handoff `passed|continue|failed` and wake waiters.
- `agm_handoff_help` — return schema and flag/JSON parity contract.

- **Auto Deploy-Time MCP & Skill Self-Sync:** `agm deploy` automatically runs a non-fatal post-swap sync (`install_mcp_all_clients` with `isAllTargets`, `isAllInstances`, `isOnlyExisting: true`) and refreshes the 4 AGM skills (`agm-cross-instance-handoff`, `agm-loop-planner-supervisor`, `agm-pev-pipeline`, `agm-orchestrator-mcp-cli`); pass `--skip-mcp-sync` to opt out.

## Two-Way Completion & Ferry MCP Tools (4 Added in Plan 887)
- `agm_orchestrate_complete` — record explicit completion receipt & reconcile matching PEV/supervisor/prompt rows (`lowerCamelCase` JSON).
- `agm_orchestrate_check_status` — run the 5-source live ferry probe with optional stale-row reconciliation.
- `agm_pev_complete` — mark a PEV run/stage terminal and wake silent/daemon waiters.
- `agm_loop_supervise_complete` — mark a supervisor session terminal (`ready_for_audit|passed|failed`).

## Fuzzy Compact Triple-Source Combine (Plan 891)
- `agm_compact_combine_prompts` — resolve `project` by full path, exact basename, or unique starting prefix, prefer the currently running conversation when `conversationId` is omitted, and run compact deduplicated triple-source combine (`isCompact: true`, mandatory pre-cancel backup when `cancelPrevious: true`).
- Response fields include `resolvedRepoPath`, `projectMatchKind`, `resolvedConversationId`, `isCompact`, `mergedCount`, `mergedFromIds`, `cancelledIds`, `backupSnapshotId`, `newPromptId`, and `combinedPromptPreview`.

Detached IDE spawns guard `cmd.spawn()` with `StdioNoInheritGuard` (clearing Windows `HANDLE_FLAG_INHERIT`) and CLI exits flush `stdout`/`stderr`, preventing inherited-pipe shell hangs.

## Planner Supervisor MCP Tools (6 Added in Plan 882)
- `agm_loop_backup_plans`
- `agm_loop_supervise_start`
- `agm_loop_supervise_await`
- `agm_loop_supervise_verify`
- `agm_loop_supervise_redesign`
- `agm_loop_supervise_status`

## Plan Looping / Plan Tweaking (`agm loop plan-loop` / `agm_plan_loop_*`)
- **CLI Subcommands (6 + alias):** `agm loop plan-loop` (alias: `agm loop plan-tweak`) supports:
  - `start` — initialize a plan-loop run with the 6-dimension readiness rubric and configured round/confidence targets.
  - `audit` — record/evaluate an audit round against the 100-point rubric.
  - `prompt` — generate or fetch the bounded audit/fix prompt for the current round.
  - `status` — inspect a plan-loop session's current round, confidence score, and gate state.
  - `list` — list tracked plan-loop sessions and their statuses.
  - `dispatch` — hand off an approved plan via non-cancelling Auto-QE FIFO dispatch (`cancel_running_first: false`).
- **MCP Tools (6):**
  - `agm_plan_loop_start`
  - `agm_plan_loop_audit_round`
  - `agm_plan_loop_status`
  - `agm_plan_loop_list`
  - `agm_plan_loop_dispatch`
  - `agm_plan_loop_settings`
- **Global Defaults & Override Flags:**
  - Defaults: `defaultPlanLoopRounds = 2`, `defaultPlanConfidenceTargetPercent = 98`, `isPlanLoopAutoSendEnabled = true`, `isPlanLoopStrictConfidenceGate = true`.
  - Overrides: `--plan-loops <N>`, `--min-confidence <0-100>`, `--plan-auto-send`, `--plan-strict-gate`.
  - When `isPlanLoopStrictConfidenceGate = true` and the final round remains below target confidence, the loop pauses in `pausedBelowTarget` instead of dispatching.

## Audited Stop-Running, Live Run Verifier & UI/UX Self-Refining Loop (Plan 896)

### Audited Stop-Running (`agm stop-running` / `agm_stop_running_prompt`)
- **CLI (alias `stop-prompt`):** `agm stop-running --instance <id|#> [--project <path>] [--conversation <id>] --reason "<why>" [--actor <humanCli|aiAgentCli|mcpTool>] [--triggered-by <who>] [--dry-run] [--json]` (supports `#4`, `4`, or full instance ID).
- **MCP Tool:** `agm_stop_running_prompt` (required: `instanceId`, `reason`; optional: `repoPath`, `conversationId`, `actorOrigin`, `triggeredBy`, `isDryRun`).
- **Mandatory Provenance & Validation:** Empty `reason` fails fast with validation error so zero unattributed stops occur. `actorOrigin` uses `CancellationActorOriginType` (`HumanCli`, `HumanGui`, `AiAgentCli`, `McpTool`, `LoopSupervisor`, `MergeCancelRerun`, `Unknown`), alongside `triggeredBy`, `requestId`, `conversationId`, `promptId`, and a secret-scrubbed bounded `std::backtrace::Backtrace` (`<= 4096` UTF-8 bytes).
- **Triple-Sink Audit Trail:** Emits pre-stop `Attempted` and post-stop `Succeeded | NotRunning | Failed` records across all 3 sinks:
  1. `prompt_dispatch_audit.db` (unconditionally mirrors `ExplicitUserStop`)
  2. `logs/chat_cancellations.jsonl` (backwards-compatible optional fields)
  3. `app.log`
- **Safety Invariant:** `cancel_running_prompt_audited` is strictly reserved for explicit authorized stops (and `MergeCancelRerun` when cancelling previous merged prompts); automatic enqueue, send, queue, PEV, and test paths must never call it. `prompt_merger.rs` re-enqueues merged replacements with `is_bypass_dedup: true` and reports `isEnqueued: false, isDuplicateSuppressed: true` honestly if suppressed.

### Live Run Verifier (`agm confirm-running` / `agm_confirm_running`)
- **CLI (aliases `confirm-run`, `verify-running`):**
  `agm confirm-running <goal-id|slug|alias|filepath> <instance#number|slug> [-project|-p|--project <projectPath>] [--wait-secs <N>] [--allow-queued] [--json]`
  (`-project`, `-p`, and `--project` are identical; `--wait-secs <N>` polls every 3s up to `N` seconds).
- **MCP Tool:** `agm_confirm_running` (required: `goal`, `instance`; optional: `projectPath`, `waitSecs`, `isAllowQueued`).
- **Resolution Waterfalls:**
  - Goal: `PLAN-XXXX` (`LoopPlanRegistry`) -> `PL-XXXX` (`PlanLoopSessions`) -> `UIUX-XXXX` (`UiUxLoopSessions`) -> `queued-...` (`repo_prompts.db`) -> filepath (first `PLAN-|PL-|UIUX-` token or heading) -> slug/title substring.
  - Instance: numeric `seq_num` (`4`, `#4`, `instance4`, `instance#4`, `inst4`) -> exact `id` -> case-insensitive `name`.
  - Project: explicit `-project`/`-p`/`--project` -> inferred goal `repo_path` -> canonicalized current working directory.
- **4-Source Live Verification:**
  1. Instance PID alive & active CDP port responsive.
  2. `repo_prompts.db` row matching goal token & target instance/project (`dispatched | running | queued | completed | failed`).
  3. CDP `/json/list` target matching project path/name or conversation ID.
  4. `transcript_full.jsonl` (fallback `transcript.jsonl`) contains goal marker in recent `USER_INPUT` with subsequent `MODEL` step or `.db-wal` freshness (`<= 180s`).
- **States & Exit Codes (`ConfirmRunningStateType`):**
  - `RunningConfirmed` — exit `0`
  - `Completed` — exit `0`
  - `QueuedPending` — exit `0` only with `--allow-queued`, otherwise exit `1`
  - `Stalled` — exit `1`
  - `NotFound` — exit `1`
  - `InstanceOffline` — exit `1`
- **Response Fields (`lowerCamelCase`):** `state`, `instanceId`, `instanceSeqNum`, `resolvedProjectPath`, `goalToken`, `promptId`, `conversationId`, `cdpPort`, `pidAlive`, `lastTranscriptStep`, `lastTranscriptAt`, `evidenceSummary`.

### AGM UI/UX Self-Refining Loop (`agm loop uiux` / `agm_uiux_loop_*`, Preset `L15`)
- **CLI Subcommands (6):**
  - `agm loop uiux start --repo <path> --url <targetUrl> --stack <langOrStack> [--playwright-cmd "<cmd>"] [--rounds 3] [--min-confidence 98] [--executor <id>] [--json]`
  - `agm loop uiux audit <UIUX-XXXX|id> --round <N> [--rubric-json '<json>'] [--score <0-100>] [--findings-json '<json>'] [--fixes "<summary>"] [--json]`
  - `agm loop uiux prompt <UIUX-XXXX|id> [--round <N>] [--json]`
  - `agm loop uiux status <UIUX-XXXX|id> [--format markdown|json] [--json]`
  - `agm loop uiux list [--repo <path>] [--status <status>] [--limit 30] [--json]`
  - `agm loop uiux template [get | set --prefix "<text>" --suffix "<text>" --rounds <N> --min-confidence <pct> | reset] [--json]`
- **MCP Tools (5):**
  - `agm_uiux_loop_start`
  - `agm_uiux_loop_audit_round`
  - `agm_uiux_loop_status`
  - `agm_uiux_loop_list`
  - `agm_uiux_loop_template`
- **Modifiable Prefix/Suffix Templates & Defaults (`OrchestrationSettings`):**
  - `default_uiux_loop_rounds` (default `3`, clamped `1..=10`)
  - `default_uiux_confidence_target_percent` (default `98`, clamped `70..=100`)
  - `uiux_loop_prefix_template` — editable multi-line header supporting `{{language_or_stack}}`, `{{target_url}}`, `{{playwright_cmd}}`, `{{min_confidence}}`, `{{round}}`, `{{max_rounds}}`, and `{{previous_findings}}`.
  - `uiux_loop_suffix_template` — editable multi-line footer embedding the 5 GitMap UI/UX skills, Playwright visual verification, and the 8-defect 100pt rubric (see `.agents/skills/agm-loop-planner-supervisor/skill.md`).
  - Editable via `agm loop uiux template`, `agm_uiux_loop_template`, and `src/components/settings/UiUxLoopTemplateCard.tsx` (rubric bars in `src/components/loop-engineering/LoopUiUxRubricCard.tsx`).

## Weighted Markdown Verdict & Output Formatting Contract
- Render audit verdicts using `## Audit Verdict — <STATUS>` with canonical statuses: `PASS`, `READY_FOR_PLANNER_AUDIT`, `CONTINUE`, `FAIL`.
- Include the compact KPI table (`| Version | Commit | CI Gate | Waves Completed | Known Gaps |`), `### Executive Summary`, `### Verification & Test Gates`, `### Visual QA & Screenshots`, and `### Known Gaps & Caveats`.
- Embed machine-readable JSON strictly inside a hidden HTML comment (`<!-- agm:loop-verdict-json ... -->`).
- Forbidden output: visible `<<<LOOP_VERDICT_JSON>>>` fences.
- Use `agm loop format-verdict --stdin|--text <raw> [--json]` to normalize raw verdicts (`agm_pev_help` exposes `verdictFormat`, `verdictStatuses`, and `forbiddenOutput`).

## Bug Reporting API & RSA-4096 Vault
- Product: `riseup-asia/antigravity-manager` (`scopeId: sc_noo4bi1ZlhEA`).
- Secrets live strictly in `repo-secrets` (`02-antigravity-manager/vault/` and `12-bug-reporting-api/vault/`), NEVER in `repo-cache`.
- Credentials & JWT/refresh/machine tokens are sealed with pure-Rust **RSA-4096-OAEP** (`ag_rsa4096_v1_`).

## Instance Health & Guarded Recovery MCP Tools (Plan 907, 146 Built-In Tools)
- `agm_instance_health` — fast (`<2s`) lowerCamelCase health report (`{ instanceId?, isIncludeBrainBloat? }`) returning `daemonStatus`, `loginRequiredCount`, `loadingStuckCount`, `runningPromptTotal`, `queuedPromptTotal`, and per-instance `seqNum`, `pid`, `cdpPorts`, `maskedEmail`, `accountStatus`, `screenState`, `isLoginScreen`, `isLoadingScreen`, `stuckDurationSecs`, `targets[]`, `runningProjects[]`, `runningPromptCount`, `queuedPromptCount`, `isProtectedByRunningPrompt`, and `recommendedAction`.
- `agm_instance_heal` — guarded login/loading/blank heal (`{ instanceId?, isAll?, isSwitchOnLogin?, isSwitchOnLoadingTimeout?, timeoutSecs?, isDryRun?, isForce? }`) enforcing active-prompt immunity, caller self-preservation (unless `isForce: true`), and fail-closed account quarantine before switching on `LoginOnboardingScreen`.
- `agm_instances_blank_health_check` — backward-compatible wrapper accepting all `agm_instance_health` and `agm_instance_heal` options (delegates to heal when `isHeal`, `isSwitchOnLogin`, or `isSwitchOnLoadingTimeout` is `true`).
- `agm_get_system_context` — now accepts optional `includeHealth` (default `true`) and adds top-level `daemonStatus` plus per-instance `screenHealth` (`screenState`, `health`, `isLoginScreen`, `isLoadingScreen`, `stuckDurationSecs`, `runningPromptCount`, `queuedPromptCount`, `runningProjectNames[]`, `recommendedAction`).

## Global Capture Tray & `Ctrl+PrintScreen`
- Crisp `64x64` supersampled RGBA squircle tray icons (vivid crimson REC vs sky camera idle).
- `Ctrl+PrintScreen` stops active recording (snapping a frame if needed) and pops up an always-on-top `#/capture-send` OS Send-to-IDE window anywhere on the OS.
