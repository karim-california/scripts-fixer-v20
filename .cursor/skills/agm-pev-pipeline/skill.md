---
name: agm-pev-pipeline
description: >-
  Run structured Plan -> Execute -> Verify pipelines using AGM's first-class
  `agm pev` CLI, JSON input payloads, and `agm_pev_*` MCP tools with silent
  wait modes and executor/daemon wait-owner credit optimization.
---

# AGM PEV Pipeline (`agm-pev-pipeline`)

Use `agm pev` when a task is a **single structured Plan -> Execute -> Verify workflow** rather than an open-ended multi-round loop (`agm loop`).

## 1. Non-Negotiable Safety & Credit Rules
1. **Zero Running-Prompt Cancellation:** Never cancel active user or AI prompts. `cancel_running_prompt_audited` (exposed via `agm stop-running` / `agm_stop_running_prompt`) is **strictly reserved for explicit authorized stops** with mandatory non-empty `reason`, `actorOrigin`, `triggeredBy`, bounded `Backtrace`, and triple-sink audit persistence (`prompt_dispatch_audit.db`, `logs/chat_cancellations.jsonl`, `app.log`); automatic enqueue, send, PEV, and test paths must never call it.
2. **Save Frontier Planner Credits:** Prefer `--wait-owner executor` or `--wait-owner daemon` with `--wait-mode silent` so an expensive planner model (Gemini Neon) finishes immediately after dispatch without paying to poll intermediate chatter.
3. **100% Flag & JSON Parity:** Every CLI flag mirrors lower `camelCase` JSON keys accepted via `--json-input '<json>'`, `--json-file <path>`, or `--stdin-json`.
4. **Non-Forced Test Gates:** Never pass `--force` to `agm test`; treat `deferred_queued_prompts` cleanly as paused/deferred.
5. **Weighted Markdown Output (NO Raw Sentinel Walls):** Final summaries render properly weighted Markdown (`## PEV Pipeline Verdict — <STATUS>` with canonical statuses `PASS`, `READY_FOR_PLANNER_AUDIT`, `CONTINUE`, `FAIL`; displayed in headings as `PASS | READY FOR PLANNER AUDIT | CONTINUE | FAIL`), KPI metadata table, stage table `| Stage | Instance | Status | Exit | Summary |`, `### Verification & Test Gates`, `### Visual QA & Screenshots`, `### Known Gaps & Caveats` callout, with machine metadata strictly hidden in HTML comments (`<!-- agm:loop-verdict-json ... -->`). Never dump visible fenced `<<<LOOP_VERDICT_JSON>>>` blocks. Normalize raw verdict output via `agm loop format-verdict --stdin|--text <raw> [--json]`.
6. **Task-First Line-1 Headline & Triple-Source Combine:** Lead every outbound prompt with `<Concise Task Headline> — [AGM Automation]` (metadata inside `<!-- agm:automation-meta ... -->` on Line 2). Pass `--combine-all` / `combineMode: "runningQueuedCurrent"` (`isCombineRunningAndQueued: true`) to merge ALL active Running + ALL Queued/Enqueued + Current prompt + deduplicated turn-owned Images & Files cleanly into one outbound prompt.
7. **Configurable Agent Parallelism (Default From Settings):** Pass `--max-agents`, `--parallel-read-hands`, `--parallel-work-hands` (or JSON `maxAgents`, `parallelReadHands`, `parallelWorkHands`, `isInjectParallelismDirective`); omitted values inherit global Settings defaults (`4`/`4`/`3`). Never run LF/CRLF verification checks.
8. **Two-Way Completion Receipt & Ferry Wakeup:**
   - **Way 1 — Explicit Push Receipt:** Executors submit completion via `agm pev complete <runId> [--stage plan|execute|verify] [--status completed|failed|cancelled] [--exit-code 0] [--summary "<text>"] [--json]` (MCP: `agm_pev_complete`) or `agm orchestrate complete`, recording a receipt in `task_completion_signals.db` and immediately waking `agm pev wait` by transitioning `PevRuns`/`PevStages` (and matching `active_prompts` / supervisor rows).
   - **Way 2 — 5-Source Live Ferry Probe:** Waiters also self-ferry via `agm orchestrate check-status` (alias `ferry-status`, MCP: `agm_orchestrate_check_status`), checking explicit receipts, isolated instance + host `transcript_full.jsonl` (ignoring earlier completed-turn tool calls), live CDP/process liveness, `repo_prompts.db`/`loop_root.db` counts, and defensive stale-row reconciliation.
   - **Zero-Inherit Detach:** Detached IDE spawns use `StdioNoInheritGuard` in `ProcessCommand::spawn_raw()` so caller shells never hang on inherited stdout/stderr pipes, and CLI exits flush `stdout`/`stderr`.
9. **Closed-Loop Round-Trip Advancement (Plan 890):**
   - `pev_roundtrip.rs` adds `maxRounds`, `currentRound`, and `returnToInstanceId` so `Plan -> Execute -> Verify -> LoopBack` advances automatically on stage completion instead of stopping after the first dispatched stage.
   - `isNotifyPlannerOnComplete` is actively honored on completion/loop-back, returning summaries to `returnToInstanceId` (or `plannerInstanceId`). For direct A->B messaging or pull-output forwarding without a full PEV run, see `.agents/skills/agm-cross-instance-handoff/skill.md`.
10. **Optional Pre-Execution Plan Loop Gate (Plan 895):** Before handing off `Plan -> Execute`, `agm pev run` and `agm_pev_run` accept optional Plan Loop flags to score and harden plans against the 6-dimension 100-point rubric:
    - `--plan-loops <N>` — override audit/fix rounds (global default `defaultPlanLoopRounds = 2`).
    - `--min-confidence <0-100>` — override readiness target percent (global default `defaultPlanConfidenceTargetPercent = 98`).
    - `--plan-auto-send` — enable/override Auto-QE FIFO handoff when the target is met (global default `isPlanLoopAutoSendEnabled = true`).
    - `--plan-strict-gate` — pause execution handoff in `pausedBelowTarget` when rounds finish below target (global default `isPlanLoopStrictConfidenceGate = true`).
    - Execution handoff strictly uses non-cancelling Auto-QE FIFO dispatch (`cancel_running_first: false`) so running user or AI prompts are never cancelled.
11. **Post-Dispatch Verification Gate (`agm confirm-running`, Plan 896):** After dispatching any PEV stage or goal, verify live execution across PID/CDP, `repo_prompts.db`, CDP `/json/list`, and `transcript_full.jsonl`/`.db-wal` using `agm confirm-running <goal-id|slug|alias|filepath> <instance#number|slug> [-p <projectPath>] [--wait-secs <N>] [--allow-queued] [--json]` (aliases `confirm-run`, `verify-running`; MCP: `agm_confirm_running`). Exit `0` confirms `RunningConfirmed` or `Completed` (or `QueuedPending` when `--allow-queued` is set); exit `1` flags `QueuedPending` (without `--allow-queued`), `Stalled`, `NotFound`, or `InstanceOffline`. Confirmed cross-instance sends also trigger defensive, non-stealing cross-OS taskbar/dock focus coloring (Windows/Ubuntu/macOS) with `catch_unwind` + `record_ignored_with_vars` error logging.

## 2. Core CLI Commands (Planned in Spec 885)
```bash
# Flag-driven run (executor waits silently; planner freed immediately)
agm pev run --planner 3-1881 --executor default-copy-5514 --repo . --instruction-file 02-spec/task.md --plan-enabled --execute-enabled --verify-enabled --wait --wait-owner executor --wait-mode silent --notify-planner-on-complete --json

# Optional pre-execution Plan Loop gate (non-cancelling FIFO handoff on >=98%)
agm pev run --planner 3-1881 --executor default-copy-5514 --repo . --instruction-file 02-spec/task.md --plan-loops 2 --min-confidence 98 --plan-auto-send --plan-strict-gate --json

# Full JSON input parity
agm pev run --json-input '{"plannerInstanceId":"3-1881","executorInstanceId":"default-copy-5514","returnToInstanceId":"3-1881","repoPath":".","instructionFile":"02-spec/task.md","isPlanEnabled":true,"isExecuteEnabled":true,"isVerifyEnabled":true,"maxRounds":3,"waitOwner":"daemon","waitMode":"silent","isReadIntermediate":false,"waitTimeoutSecs":1800,"pollIntervalSecs":15,"isNotifyPlannerOnComplete":true}' --json

# Stdin or JSON file
agm pev run --json-file .ai-memory/pev-request.json --json
cat request.json | agm pev run --stdin-json --json

# Inspect, complete, wait, summarize, list history, cancel, help
agm pev status <runId> --json
agm pev complete <runId> --stage execute --status completed --exit-code 0 --summary "<1 line>" --json
agm pev wait <runId> --wait-owner daemon --wait-mode silent --timeout-secs 1800 --json
agm pev summary <runId> --format md --json
agm pev history --repo . --limit 20 --json
agm pev cancel <runId> --json
agm pev help --json

# Format raw verdict text into Weighted Markdown with hidden JSON comment
agm loop format-verdict --stdin|--text <raw> [--json]

# Post-dispatch live verification gate (4-source check)
agm confirm-running <goal-id|slug|alias|filepath> <instance#number|slug> -p <projectPath> [--wait-secs 30] [--allow-queued] --json

# Explicit authorized stop ONLY (mandatory reason + triple-sink audit trail)
agm stop-running --instance <id|#> --project <path> --reason "<explicit authorized reason>" --actor aiAgentCli --json
```

## 3. Wait Owner & Wait Mode Matrix

| `waitOwner` | `waitMode` | Behavior | Best For |
| :--- | :--- | :--- | :--- |
| `executor` | `silent` | Planner returns immediately; executor waits quietly & emits final summary | Default (saves planner tokens) |
| `daemon` | `silent` | Zero-token AGM daemon polls completion & notifies planner on finish | Long builds / E2E / overnight runs |
| `planner` | `silent` | Planner waits quietly without reading intermediate transcript chatter | Short quick checks |
| `planner` | `verbose` | Planner streams stage status transitions while waiting | Interactive debugging |
| `none` | `silent` | Fire-and-forget dispatch; inspect later with `agm pev status <runId>` | Batch queueing |

## 4. MCP Tool Parity (7 Tools)
- `agm_pev_run` — accepts optional pre-execution Plan Loop overrides matching `--plan-loops`, `--min-confidence`, `--plan-auto-send`, and `--plan-strict-gate`.
- `agm_pev_status`
- `agm_pev_complete`
- `agm_pev_wait`
- `agm_pev_summary`
- `agm_pev_history`
- `agm_pev_help`

Related Plan 896 guard/verifier MCP tools: `agm_confirm_running` (post-dispatch 4-source live run check) and `agm_stop_running_prompt` (explicit authorized audited stop only; mandatory `reason`).

All inputs and outputs use strict lower `camelCase` JSON.
