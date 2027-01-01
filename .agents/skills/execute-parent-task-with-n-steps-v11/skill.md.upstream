---
name: execute-parent-task-with-n-steps-v11
description: >-
  Plan-Dispatch and Executor Self-Verify 800-step engine (V11 v11.1.0) without
  return-to-sender cross-instance bounce-back. Enforces Always-Compact .md
  dispatch (running + queued + incoming -> .ai-memory/compacted-prompts/, Line 1
  @[rel-path], full compacted text inline), --new/--pin/--unpin/rp CLI & MCP
  parity, pinned-first reuse, 7-step skeptical self-verification internally in
  the executor instance (maxRounds=3), Audit Verdict PASS or FAIL with 4
  Completion Tables, and local plan archiving.
---

# Execute Parent Task V11 (`v11.1.0`) — Always-Compact `.md` Dispatch + CLI/MCP `--new`/`--pin`/`--unpin`/`rp` + In-Executor 7-Step Self-Verification (NO Return-to-Sender)

> **Canonical Prompt:** `01-prompts/14-execute/14-execute-parent-task-with-n-steps-v11.md`
> **Read Full Prompt Before Acting:** `gitmap cat 01-prompts/14-execute/14-execute-parent-task-with-n-steps-v11.md`
> **THE ONE DIFFERENCE FROM V10 (`v10.3.0`):** Phase 3 (`7-Step Deep Verification`) runs **inside the Executor** immediately after Phase 2 — with **NO Return-to-Sender** (`returnToSenderEnabled: false`). Everything else remains identical.
>
> [/goal](slashCommand;goal) **No Early Stop · Weighted Per-Task Self-Loop:** Give EVERY discrete user request item its **OWN** top-level weighted `Task-01..Task-NN` with dedicated step budgets (`P001..P400` + `E001..E400` + internal self-fix rounds up to `maxRounds = 3`), spawn `A=3, H=2, Capacity=6` subagents with dynamic join, never fold items into thin subtasks, and self-loop continuously until every `Task-XX`, `V01..VNN` gate, 4 Completion Tables, push (`No Push = Not Done`), and internal Phase 3 self-verification pass.
> [/learn](slashCommand;learn) Read `.ai-memory/strictly-avoid.md`, `.ai-memory/avoid/`, past `RCA`s (`.ai-memory/rca/`, `02-spec/22-app-issues/`), and `agm loop history-intel` first; embed guardrails; persist every new defect as strict 4+1 `RCA` (**What**, **Why**, **How**, **Solution**, **+ What to learn**).
> [/plan](slashCommand;plan) Complete exhaustive, Low-Tier Gemini Hydrogen Low/Medium-ready planning before dispatch (`PLAN_COMPLETE_GATE`).
> **Companion Skills:**
> - `@[execute-parent-task-with-n-steps-v10](directory;.agents/skills/execute-parent-task-with-n-steps-v10)` *(frozen V10 reference — do NOT edit)*
> - `@[agm-cross-instance-handoff](directory;.agents/skills/agm-cross-instance-handoff)`
> - `@[agm-loop-planner-supervisor](directory;.agents/skills/agm-loop-planner-supervisor)`
> - `@[agm-orchestrator-mcp-cli](directory;.agents/skills/agm-orchestrator-mcp-cli)`
> - `@[agm-pev-pipeline](directory;.agents/skills/agm-pev-pipeline)`
> - `@[gitmap](directory;.agents/skills/gitmap)`
> - `@[fix-with-rca](directory;.agents/skills/fix-with-rca)`

## 1. 3-Phase V11 Self-Verifying Contract (`Origin -> Executor Implement -> Executor Self-Verify`, NO Return)

1. **Phase 1 — `ORIGIN_PLAN_DISPATCH` (`P001..P400`, Optional in Origin/Ultra):**
   - Run Turn-1 Deep Comprehension, `A = 3` read-only `research` subagents, 3-Stage `/learn` RCA & `.ai-memory/strictly-avoid.md` audit, and `A = 3` disjoint `self` spec/plan subagents (zero app source edits in Origin when dispatching remotely!).
   - Author `02-spec/21-app/<nn>-<slug>/`, `.ai-memory/plans/pending/<nn>-<slug>.md`, `.ai-memory/plans/subtasks/<nn>-<slug>/{00-start-here.md, 01-waves-execution-guide.md, 02-verification.md}`, and `04-goal-ai-execution-instructions.md` with **ZERO reduction** of the 12-Pillar V6 Coding Guidelines, Stack Overrides (`Antigravity-Manager` Rust/TS `agm test`/`agm bump`/`agm deploy`, `gitmap` Go, `bug-reporting-api` PHP), `R1`–`R16`, and `/learn` guardrails.
   - Pass all 8 `PLAN_COMPLETE_GATE` checks (stamping the V11 Self-Verification Contract with `returnToSenderEnabled: false`), run `--dry-run`, dispatch non-cancelling FIFO with canonical `--repo` (`git rev-parse --show-toplevel`, NEVER bare `.` per `RCA 902`), verify via `agm confirm-running`, and **DONE** (Origin expects NO return message).
2. **Phase 2 — `EXECUTOR_IMPLEMENT` (`E001..E400` effort-proportional):**
   - Implement all waves with `A = 3` subagents under 100% 12-Pillar Guidelines + Stack Overrides + `/learn` guardrails, pass local gates `V01..VNN`, record verbatim outputs in `verificationLedgerPath`, and commit/push cleanly via GitMap (`No Push = Not Done`).
   - **Direct Local Transition — NO Return-to-Sender:** Immediately transition locally to Phase 3 inside the **SAME executor instance**. Do **NOT** send verification back to Origin!
3. **Phase 3 — `EXECUTOR_INTERNAL_SELF_VERIFY` (7-Step Skeptical Auditor on `HEAD`, SAME Executor):**
   - Spawn a read-only `research` verifier subagent on current `HEAD` (after `git diff` / `git status` check), read **actual code on disk** against task intent/assumptions (`GAP-xx`), run **Playwright live UI inspection + `read_file` PNG review + UI/UX observation notes** for ALL UI-based tasks (`UI-GAP-xx`), emit the **Coding Guideline Compliance Audit** (`<=300L` files / `.tsx <=100L`, `<=15L` funcs, simplified `if/else`, zero nested `if`s, positive `is*`/`has*` booleans, leaf error sovereignty, enums/`byteenum`, SQL repos — `CG-GAP-xx`), audit `verificationLedgerPath`, fix defects internally across `2-3+` rounds (`maxRounds = 3`), emit `## Audit Verdict — PASS` (or `FAIL` at `maxRounds`) + 4 Completion Tables, archive plan to `.ai-memory/plans/completed/`, commit & push, and **STOP cleanly**.

## 2. V11 Self-Verification Metadata Block (Stamp in Every `/goal` File — NO Return-to-Sender)

```yaml
# V11 Self-Verification Contract (NO RETURN-TO-SENDER — DO NOT REMOVE)
returnToSenderEnabled: false
selfVerifyMode: true
maxRounds: 3
planPath: ".ai-memory/plans/pending/<nn>-<slug>.md"
specDir: "02-spec/21-app/<nn>-<slug>"
verificationLedgerPath: ".ai-memory/plans/subtasks/<nn>-<slug>/02-verification.md"
instructionFile: "02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md"
executorInstanceId: "<target-executor-id>"
```

*(Note: No `originInstanceId`, `originSeqNum`, `originConversationId`, `originRepoPath`, or `handoffId` return-to-sender callback is required.)*

## 3. Executor Phase 3 — 7 Skeptical Self-Verification Steps (Same Executor Instance)

1. **Step 1 — Sync & Diff Audit:** Inspect local diffstat, commit SHAs, upstream sync status, and working tree cleanliness; confirm zero unrelated dirty files touched and zero secrets committed.
2. **Step 2 — Actual-Code vs. Task-Assumption Audit (`GAP-xx`):** Re-read `planPath`, `specDir`, and `instructionFile`; inspect real files on disk via GitMap (`gitmap cat`, `gitmap aum search`); flag any stub, dead wire-up, or unverified assumption as `GAP-xx`.
3. **Step 3 — Playwright Live UI Inspection (`UI-GAP-xx`):** For any UI change, capture desktop (`1440x900`) and mobile (`390x844`) screenshots, verify zero console/network/overflow errors, inspect every `.png` directly via `read_file`, and record `UI/UX Visual Verification Notes`.
4. **Step 4 — Coding-Guideline Compliance Audit (`CG-GAP-xx`):** Check file caps (`<= 300L`, `.tsx <= 100L`), function caps (`<= 15L`), zero nested `if`s, simplified `if/else`, positive `is*`/`has*` booleans, error sovereignty, enums, LF endings, repo-relative paths, and zero secrets; emit compliance scorecard table.
5. **Step 5 — Ledger Audit:** Read `verificationLedgerPath` verbatim; confirm zero `NOT DONE`, skipped, or fake-green rows; re-run thin or stale checks immediately.
6. **Step 6 — Cumulative-Context Internal Self-Fix Round (`N+1` up to `maxRounds = 3`):** When any `GAP-xx`, `CG-GAP-xx`, or `UI-GAP-xx` remains and `loopRound < maxRounds`, fix all defects internally in the **SAME executor instance** with cumulative round tracking — **ZERO cross-instance bounce-back** and zero return message to Origin.
7. **Step 7 — Final Verdict, 4 Completion Tables & Archive:** Emit `## Audit Verdict — PASS` (or `## Audit Verdict — FAIL` at `maxRounds`), render all 4 Completion Tables (`Task Matrix`, `Coding Guidelines`, `File Ownership`, `Git Delivery`), archive plan from `.ai-memory/plans/pending/` to `.ai-memory/plans/completed/`, commit & push cleanly, and **STOP**.

## 4. Executor Phase 3 Decision Tree (`GREEN` vs `INTERNAL_SELF_FIX_LOOP` vs `ESCALATED_MAX_ROUNDS`)

| Condition on `HEAD` | Decision & Heading | Required Executor Action |
| :--- | :--- | :--- |
| Zero `GAP-xx`, zero `CG-GAP-xx`, zero `UI-GAP-xx` (Playwright PNGs verified when UI task) | **`GREEN`** (`## Audit Verdict — PASS`) | Emit `GREEN` card + `Coding Guideline Compliance Audit` + `UI/UX Visual Verification Notes (Playwright)` + 4 Completion Tables + hidden `<!-- agm:loop-verdict-json ... -->`, archive plan to `.ai-memory/plans/completed/`, commit & push, **STOP (NO Return-to-Sender)**. |
| Any functional, coding-guideline, or Playwright UI/UX gap found AND `loopRound < maxRounds` | **`INTERNAL_SELF_FIX_LOOP`** (`CONTINUE`) | Record cumulative Round `1..N` ledger + exact `file:line` `GAP`/`CG-GAP`/`UI-GAP`, fix all defects directly inside the **SAME `executorInstanceId`**, re-run affected checks + push, and re-run Steps 1–5 internally (`maxRounds = 3`). |
| Gaps remain AND `loopRound >= maxRounds` (default `3`) | **`ESCALATED_MAX_ROUNDS`** (`## Audit Verdict — FAIL`) | Hard anti-infinite-loop stop; emit `FAIL` card with exact unresolved `GAP`/`CG-GAP`/`UI-GAP` items + 4 Completion Tables + hidden JSON; **STOP FOR HUMAN REVIEW (NO Return-to-Sender)**. |

*(Weighted Markdown Rule: NEVER emit visible raw `<<<LOOP_VERDICT_JSON>>>` walls; place machine JSON strictly inside `<!-- agm:loop-verdict-json ... -->`.)*

## 5. Optional Origin Auto-Discovery, Dispatch & `agm confirm-running` Quick Reference

```bash
# 1. Auto-discover canonical repo root (RCA 902) and target executor health
git rev-parse --show-toplevel
agm mcp context --include-health --json
agm qe diagnose -i <executorInstanceId>

# 2. Mandatory V11 Always-Compact .md Dispatch (running + queued + incoming -> .ai-memory/compacted-prompts/<ts>-<slug>.md, Line 1 @[rel-path], full text inline)
agm orchestrate compact-combine --instance <executorInstanceId> --project "<canonicalRepoPath>" \
  --write-compact-file \
  --prompt "/goal [V11 Round 1/3] Execute Plan <NN> via 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md and self-verify locally (NO Return-to-Sender)." \
  --dispatch-policy merge-keep --dry-run --json
# Optional conversation flags: --new (<folder-slug>-run, never "project-run"), --pin / --unpin (idempotent annotations/<cid>.pbtxt)
# Reuse ladder without --new: Pinned root chat -> Active/Latest root chat -> Auto-Create <folder-slug>-run
# Live running/queued snapshot: agm instance rp [<instance>] --json | MCP: agm_instance_running_prompts, agm_pin_conversation, isWriteCompactFile: true
agm loop plan-run --planner <originInstanceId> --executor <executorInstanceId> \
  --repo "<canonicalRepoPath>" \
  --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md \
  --conv-mode reuse_latest --dispatch-policy fifo --combine-all --compact-combine --rounds 3 --dry-run --json
agm handoff send --from <originInstanceId> --to <executorInstanceId> \
  --repo "<canonicalRepoPath>" \
  --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md \
  --format md --json

# 3. Mandatory 4-source live pickup confirmation (initial Origin -> Executor dispatch only)
agm confirm-running 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md <executorInstanceId> -p "<canonicalRepoPath>" --wait-secs 30 --allow-queued --json
```

## 6. V11 Full V6 Parity: Weighted Tasks, Self-Loop, Heatmap, `mbud`, 4 Tables & Strict `RCA` (`Spec 593`)

1. **Mandatory Turn-1 Weighted `Task-01..Task-NN` Breakdown (V6 7-Field Schema, `PLAN_COMPLETE_GATE #1`):**
   Every discrete user item gets its **OWN** top-level numbered task — NEVER folded into thin subtasks — with ALL fields: `State`, `Understood / AI Comprehension`, `Azure AI / Model Runtime Context`, `Weight & Step Allocation`, `Intent & Technical Deliverables`, `Negative Boundaries & Invariants`, `Disjoint File Boundaries`, and `Verification Evidence Contract`.
2. **Low-Tier Gemini Hydrogen Low/Medium Precision Contract:** Every micro-batch (`<= 5-8` files) specifies: exact repo-relative path + verified `file:line`, exact symbol/selector/route/table, concrete minimal before/after patch, static cap check, and 1-line verification command.
3. **Strict `RCA` 4+1 Structure:** Always spell **`RCA`** accurately. Document every bug/regression/failed gate using **What**, **Why**, **How**, **Solution**, **+ What to learn** (appended below `<!-- gitmap-local -->` in `.ai-memory/strictly-avoid.md`, stored in `.ai-memory/rca/` or `02-spec/22-app-issues/`). Read `.ai-memory/strictly-avoid.md` and latest RCAs before Wave 1.
4. **Folder Separation Rule:** Keep `.ai-memory/plans/pending/<nn>-<slug>.md` as a concise index (`<= 90L`) and place exhaustive modular specs (`<= 195L` each) under `02-spec/21-app/<nn>-<slug>/` and atomic steps in `.ai-memory/plans/subtasks/<nn>-<slug>/`.
5. **SQLite Task DB, Heatmap, Dynamic Join & `mbud` Red Alert:** Track every `Task-XX` via `gitmap agent task init|status` & `subtask add|claim|join|complete`, log decisions via `gitmap heatmap log` / `update` / `tree` / `agent heatmap`, keep `A=3, H=2, Capacity=6` pinned via zero-idle respawn/join, and persist unresolved missing assets using the `[!CAUTION]` red `mbud` alert into `.ai-memory/ambiguity/new/`.
6. **Mandatory 4 Completion Tables, Masked Verification Script & Design-System Refs:** Emit Table 1 (`Task-01..NN` vertical, never concatenated), Table 2 (Guidelines), Table 3 (Disjoint File Ownership), Table 4 (Git Delivery & Self-Verify Closure), Masked Verification Script (zero secrets), and Independent AI Audit Prompt. Reference `02-spec/07-design-system/` (`00-`, `47-`, `53-`, `69-`, `80-`, `81-`, `82-`, `83-`) + `D-THEME-31`; never delete prior specs, `.ai-memory/` records, or frozen V6–V10 execute prompts.
7. **Pre-Existing Dirty-File Protection:** Inspect `git status -s` first, never revert or `git add -A` over unrelated dirty files, and close cleanly inside Executor after Phase 3 `PASS` (**NO Return-to-Sender**).

> V6 (`02-...-v6.md`), V7 (`02-...-v7.md`, `09-...-v7.md`), V8 (`02-...-v8.md`, `10-...-v8.md`), V9 (`12-...-v9.md`), and V10 (`13-...-v10.md`) remain completely untouched.
