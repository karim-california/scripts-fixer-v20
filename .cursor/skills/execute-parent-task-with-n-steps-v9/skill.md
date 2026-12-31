---
name: execute-parent-task-with-n-steps-v9
description: >-
  800-step dual-phase Ultra Plan-First, /learn-driven, and AGM Cross-Instance
  Dispatch engine (V9 v9.1.0). Completes Phase 1 planning (P001-P400) 100% in
  the running Ultra instance with PLAN_COMPLETE_GATE and Gap Analysis before
  dispatching Phase 2 atomic execution (E001-E400, effort-proportional) to the
  target instance via AGM.
---

# Execute Parent Task V9 (`v9.1.0`) — 800-Step Dual-Phase Ultra Plan-First, `/learn` RCA & AGM `/goal` Dispatch

> **Canonical Prompt:** `01-prompts/14-execute/12-execute-parent-task-with-n-steps-v9.md`
> **Read Full Prompt Before Acting:** `gitmap cat 01-prompts/14-execute/12-execute-parent-task-with-n-steps-v9.md`
> **Companion Skills:**
> - `@[gitmap](directory;.agents/skills/gitmap)`
> - `@[agm-orchestrator-mcp-cli](directory;.agents/skills/agm-orchestrator-mcp-cli)`
> - `@[agm-loop-planner-supervisor](directory;.agents/skills/agm-loop-planner-supervisor)`
> - `@[agm-cross-instance-handoff](directory;.agents/skills/agm-cross-instance-handoff)`
> - `@[agm-pev-pipeline](directory;.agents/skills/agm-pev-pipeline)`
> - `@[fix-with-rca](directory;.agents/skills/fix-with-rca)`

## Core Operating Contract (V9)

1. **800-Step Dual-Phase Contract (`P001–P400` HERE + `E001–E400` Target Instance):**
   - **Phase 1 (`P001..P400`, ceiling `400` steps — 100% HERE in Ultra):** Run discovery (`A = 3` `research`), 3-stage `/learn` RCA & `strictly-avoid.md` audit, stage all uploaded screenshots into `02-spec/21-app/<nn>-<slug>/assets/`, author canonical spec (`02-spec/21-app/<nn>-<slug>/`), atomic step plan (`.ai-memory/plans/pending/<nn>-<slug>.md`), subtasks & ledger (`.ai-memory/plans/subtasks/<nn>-<slug>/`), unabridged `/goal` instruction (`04-goal-ai-execution-instructions.md`), and **Blind-Verifier Gap Analysis (`P350..P400`, `>=98%` low-tier readiness)**. Do **NOT** edit application source files (`cli/`, `src/`, `app/`, `tests/`, `scripts/`), run implementation builds, or touch unrelated dirty files in Ultra.
   - **Phase 2 (`E001..E400`, ceiling `400` steps — Target Executor Instance):** Every step is atomic (exact file, line range, symbol, edit, 1-command check). **Effort-proportional:** if execution finishes cleanly in fewer steps, zero artificial padding/filler.
   - **`PLAN_COMPLETE_GATE` (Anti-Premature-Dispatch):** Live dispatch is FORBIDDEN until all 7 checks pass (`REQ-01..NN` mapped, 4-part RCAs grounded on HEAD, images staged in `assets/`, linters exit `0`, Gap Analysis reports `0` critical gaps, `--dry-run` passes, and if the user asked to review/discuss or ambiguities remain, **HOLD live dispatch after `--dry-run`**).
   - **Auditable Stop-and-Replan:** Default stays non-cancelling FIFO (`cancel_running_first: false`). If the user explicitly asks to stop a mistaken prior dispatch first, inspect `agm orchestrate running` + `agm qe status`, stop with explicit audit reason, finish Phase 1 locally here, then re-dispatch.
   - **SSOT-First & Multi-Repo Ordering:** Edit V9 in `gitmap` (Root SSOT) FIRST and sync to fleet repos. Order multi-repo waves by dependency (`API -> Client -> Spec/Docs`) with separate atomic commits per repo.
2. **Crystal-Clear 3-Stage `/learn` Loop (Past RCAs + `strictly-avoid.md`):**
   - **Inbound:** Read `.ai-memory/what-to-read.md`, `.ai-memory/strictly-avoid.md`, `.ai-memory/avoid/` (`00`..`06`), `.ai-memory/coding-guidelines.md`, past RCAs in `.ai-memory/rca/` and `02-spec/22-app-issues/`, plus `agm loop history-intel --repo . --limit 20 --json` and `agm loop observe-memory --repo . --topic "<topic>" --json`.
   - **Embedded:** Translate every relevant past RCA and `strictly-avoid` rule into an explicit `## /learn — Past Mistakes & Never-Repeat Guardrails` block inside `04-goal-ai-execution-instructions.md`.
   - **Outbound:** Require the executor to record new bugs/failures as 4-part RCAs (`.ai-memory/rca/resolved/` or `02-spec/22-app-issues/`), append durable anti-patterns below `<!-- gitmap-local -->` in `.ai-memory/strictly-avoid.md` (NEVER overwrite existing rules), and propose skill upgrades via `agm loop skill-enhance` when relevant.
3. **Zero Coding Guideline Reduction (Stack-Adaptive 12-Pillar V6 Matrix):**
   - Embed ALL 12 V6 Coding Guideline pillars + explicit `What to Follow` vs `What NOT to Follow` checklists + **target-repo Stack Overrides** into the `/goal` instruction:
     - *Universal:* leaf error sovereignty (zero `_ = err`, zero `os.Exit` in leaves, typed `ExitCodeType`), `Result[T]` + `types.go`, `*Params` structs (`>2–3` args), zero magic strings + PascalCase `Type` enums, `<=15L` functions (`<=8L` ideal), `<=300L` files (`.tsx <=100L`), blank lines before `if`/after `}`/before `return`, `is*`/`has*` positive booleans only + zero nested `if`s, centralized `timeutil`, zero inline `if err := fn(); err != nil`, multiline args (`>2`), SQL Repository Pattern + enum dispatch, UNIX LF, strict repo-relative paths, GitMap search primacy, local build/test (`R1`), hermetic unit tests, atomic `gitmap cpf/cbf/cfr/cpc` push (`No Push = Not Done`).
     - *`Antigravity-Manager` (Rust/TS Tauri):* Rust `AppError` / `record_ignored` + `// Justification:`, TS `useErrorStore`, **mandatory `agm test enqueue --stdin && agm test`** (ban raw `cargo test`/`npm run build`/`--force`), separate test files.
     - *`gitmap` (Go):* `*appfault.AppError`, `Result[T]`, `byteenum`, `go test`, `gitmap swap-binary`.
     - *`bug-reporting-api` (PHP/Laravel):* `ServiceResult` + `AppError` + `ErrorCodeType` + `HttpStatusType` + PHPUnit.
4. **Mandatory Subagents (`A = 3`, `H = 2`, Capacity = 6):**
   - Spawn `A = 3` read-only `research` subagents for discovery & `/learn` RCA auditing, then `A = 3` disjoint `self` subagents for spec/plan/subtask authoring (zero file overlap, zero worker `git` commands, zero solo spec authoring).
5. **AGM Auto-Discovery, Safe Non-Cancelling Dispatch & Compact/Combine Examples:**
   - **Auto-discover caller, real repo root & target health/latest chat:**
     ```bash
     agm orchestrate whoami --json
     agm mcp context --include-health --json
     agm orchestrate running --instance <target> --repo . --json
     agm qe diagnose -i <target>
     ```
     *(Guard: verify `resolvedRepoPath` is the real repo root — NEVER a temp clone under `Temp/...` — and never cancel running prompts by default.)*
   - **Standard Full `/goal` FIFO Dispatch (`--dry-run` first, then live):**
     ```bash
     agm loop plan-run --planner <self> --executor <target> --repo . \
       --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md \
       --conv-mode reuse_latest --dispatch-policy fifo --dry-run --json
     # Or direct file handoff:
     agm handoff send --from <self> --to <target> --repo . \
       --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md \
       --format md --json
     ```
   - **Compact / Triple-Source Combine Mode (When User Asks for `"compact"` or Combining Active/Queued Prompts):**
     ```bash
     # Compact pointer /goal envelope (keeps full spec & 12-Pillar guidelines on disk + critical guardrails inline)
     agm orchestrate compact-combine --instance <target> --project . \
       --prompt "/goal Execute Plan <NN> following 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md — enforce all 12-Pillar V6 Coding Guidelines & /learn RCA guardrails." \
       --dispatch-policy merge-keep --dry-run --json
     # Or loop plan-run with compact combine:
     agm loop plan-run --planner <self> --executor <target> --project . \
       --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md \
       --combine-all --compact-combine --dispatch-policy merge-keep --dry-run --json
     ```
     *(MCP equivalent: `agm_compact_combine_prompts`. Pass `--cancel-previous --dispatch-policy merge-cancel-rerun` ONLY when explicitly requested by the user — creates mandatory pre-cancel backup.)*
   - **Optional Pre-Dispatch Plan Loop (`>=98%`) or Closed-Loop Roundtrip:**
     ```bash
     agm loop plan-loop start --planner <self> --executor <target> --repo . --goal "<goal>" --plan-loops 2 --min-confidence 98 --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md --json
     agm handoff roundtrip --from <self> --to <target> --return-to <self> --repo . --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md --max-rounds 3 --format md --json
     agm pev run --planner <self> --executor <target> --repo . --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md --plan-enabled --execute-enabled --verify-enabled --wait-owner daemon --wait-mode silent --notify-planner-on-complete --json
     ```
   - **Mandatory Post-Dispatch Live Verification Gate:**
     ```bash
     agm confirm-running 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md <target> -p . --wait-secs 30 --allow-queued --json
     ```
     Report exact `promptId` and `state` (`RunningConfirmed` / `QueuedPending` / `Blocker`), then **STOP immediately in Ultra**.

> V6 (`02-...-v6.md`), V7 (`02-...-v7.md`, `09-...-v7.md`), and V8 (`02-...-v8.md`, `10-...-v8.md`) stay untouched as local-execution engines.
