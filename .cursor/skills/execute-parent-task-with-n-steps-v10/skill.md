---
name: execute-parent-task-with-n-steps-v10
description: >-
  Closed-Loop Origin-Aware 800-step Ultra Plan-First, /learn-driven, AGM
  Cross-Instance Dispatch, Mandatory Executor Return-to-Sender Verification,
  and Autonomous Delta-Plan Loop engine (V10 v10.0.0). Preserves 100% of V9
  while stamping Origin Return-Address Metadata, enforcing Executor return back
  to Origin on HEAD, and deciding GREEN (PASS), DELTA_PLAN_LOOP (CONTINUE), or
  ESCALATED_MAX_ROUNDS (FAIL).
---

# Execute Parent Task V10 (`v10.0.0`) — Closed-Loop Origin-Aware Plan, Return-to-Sender Verification & Delta-Plan Loop

> **Canonical Prompt:** `01-prompts/14-execute/13-execute-parent-task-with-n-steps-v10.md`
> **Read Full Prompt Before Acting:** `gitmap cat 01-prompts/14-execute/13-execute-parent-task-with-n-steps-v10.md`
> **Companion Skills:**
> - `@[agm-v10-closed-loop](directory;.agents/skills/agm-v10-closed-loop)` *(planned in AGM Plan `931`)*
> - `@[agm-cross-instance-handoff](directory;.agents/skills/agm-cross-instance-handoff)`
> - `@[agm-loop-planner-supervisor](directory;.agents/skills/agm-loop-planner-supervisor)`
> - `@[agm-orchestrator-mcp-cli](directory;.agents/skills/agm-orchestrator-mcp-cli)`
> - `@[agm-pev-pipeline](directory;.agents/skills/agm-pev-pipeline)`
> - `@[gitmap](directory;.agents/skills/gitmap)`
> - `@[fix-with-rca](directory;.agents/skills/fix-with-rca)`

## 1. 3-Phase V10 Closed-Loop Contract (`Origin <-> Executor <-> Origin`)

1. **Phase 1 — `ORIGIN_PLAN_DISPATCH` (`P001..P400` in Origin/Ultra, Round 1):**
   - Run Turn-1 Deep Comprehension, `A = 3` read-only `research` subagents, 3-Stage `/learn` RCA & `.ai-memory/strictly-avoid.md` audit, and `A = 3` disjoint `self` spec/plan subagents (zero app source edits in Origin!).
   - Author `02-spec/21-app/<nn>-<slug>/`, `.ai-memory/plans/pending/<nn>-<slug>.md`, `.ai-memory/plans/subtasks/<nn>-<slug>/{00-start-here.md, 01-waves-execution-guide.md, 02-verification.md}`, and `04-goal-ai-execution-instructions.md` with **ZERO reduction** of the 12-Pillar V6 Coding Guidelines, Stack Overrides (`Antigravity-Manager` Rust/TS `agm test`/`agm bump`/`agm deploy`, `gitmap` Go, `bug-reporting-api` PHP), `R1`–`R16`, and `/learn` guardrails.
   - Pass all 8 `PLAN_COMPLETE_GATE` checks (including stamping the Origin Return-Address Envelope with canonical `originRepoPath` via `git rev-parse --show-toplevel` — NEVER bare `.` on live dispatch per `RCA 902`), run `--dry-run`, dispatch non-cancelling FIFO, verify via `agm confirm-running`, and **YIELD**.
2. **Phase 2 — `EXECUTOR_IMPLEMENT -> EXECUTOR_RETURN_TO_SENDER` (`E001..E400` effort-proportional):**
   - Implement all waves with `A = 3` subagents under 100% 12-Pillar Guidelines + Stack Overrides + `/learn` guardrails, pass local gates `V01..VNN`, record verbatim outputs in `verificationLedgerPath`, and commit/push cleanly via GitMap (`No Push = Not Done`).
   - **MANDATORY Final Gate — NEVER Silently Stop:** Send verification back to `originInstanceId` with the SAME Plan, Spec, Verification Ledger, Goal, and `HEAD` commit SHA, then confirm Origin pickup via `agm confirm-running`.
3. **Phase 3 — `ORIGIN_VERIFY_AUDIT` (Skeptical Auditor on `HEAD`):**
   - Run `gitmap pull`, inspect `git log` / `git diff` / `git status`, cross-check EVERY `REQ-01..NN` and plan step against actual code on disk, audit `verificationLedgerPath` (zero `NOT DONE` or fake-green rows; re-run thin checks), audit 12-Pillar Guidelines + `/learn` RCAs + parity, and decide autonomously (`GREEN` vs `DELTA_PLAN_LOOP` vs `ESCALATED_MAX_ROUNDS`).

## 2. Mandatory Origin Return-Address Metadata Block (Stamp in Every `/goal` & Delta File)

Auto-discover via `agm orchestrate whoami --json`, `$ANTIGRAVITY_CONVERSATION_ID`, and `git rev-parse --show-toplevel` (NEVER pass bare `.` on live dispatch per `RCA 902`):

```yaml
# V10 Closed-Loop Return-Address Contract (MANDATORY — DO NOT REMOVE)
originInstanceId: "<sender-instance-id>"          # e.g. 3-1881
originSeqNum: "<sender-seq-num>"                  # e.g. #3
originConversationId: "<sender-conversation-id>"  # exact origin chat ID (or empty -> fallback reuse_latest)
originRepoPath: "<canonical-repo-path>"           # canonicalized repo root (never ".")
executorInstanceId: "<target-executor-id>"        # e.g. 2-1868 or default-copy-5514
planPath: ".ai-memory/plans/pending/<nn>-<slug>.md"
specDir: "02-spec/21-app/<nn>-<slug>"
verificationLedgerPath: ".ai-memory/plans/subtasks/<nn>-<slug>/02-verification.md"
instructionFile: "02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md"
handoffId: "<ho-... or none>"
loopRound: 1
maxRounds: 3
```

## 3. Mandatory Executor Return-to-Sender Commands (Phase 2 Final Gate)

**Primary V10 Native Command (AGM Plan `931`+, MCP: `agm_handoff_return_verify`):**
```bash
agm handoff return-verify \
  --handoff-id "<handoffId>" --from "<executorInstanceId>" \
  --to "<originInstanceId>" --to-conversation "<originConversationId>" \
  --repo "<canonicalRepoPath>" --plan-path "<planPath>" --spec-dir "<specDir>" \
  --verdict-path "<verificationLedgerPath>" --instruction-file "<instructionFile>" \
  --round <loopRound> --max-rounds <maxRounds> --commit-sha "<headSha>" \
  --summary "<concise summary + test proof>" --format md --json
```

**Immediate Backward-Compatible Fallback (Works TODAY on AGM `v5.275.0`):**
```bash
agm orchestrate complete --instance "<executorInstanceId>" --repo "<canonicalRepoPath>" --status ready_for_audit --summary "<summary>" --json
agm orchestrate send \
  --instance "<originInstanceId>" --repo "<canonicalRepoPath>" \
  --conversation "<originConversationId-or-latest>" --dispatch-policy fifo \
  --file "<verificationLedgerPath>" --tag "v10_return_verify_r<loopRound>" \
  --prompt "[V10 RETURN-TO-SENDER VERIFICATION | Round <loopRound>/<maxRounds>] Executor <executorInstanceId> completed Plan <NN> on <headSha>. Same Plan: @[<planPath>]. Same Spec: @[<specDir>]. Ledger: @[<verificationLedgerPath>]. Goal: @[<instructionFile>]. Skeptically verify HEAD against every REQ, step, gate, 12-Pillar guideline, and /learn RCA; emit GREEN (PASS), author Delta Plan Round <loopRound+1>, or escalate FAIL at maxRounds." \
  --json
agm confirm-running "<verificationLedgerPath>" "<originInstanceId>" -p "<canonicalRepoPath>" --wait-secs 20 --allow-queued --json
```
*(Unmatched Origin Workspace Guard: if `QueuedPending` / `[workspace_window_unmatched]`, report exact `promptId` and `agm qe retry <promptId> --json` honestly — NEVER force-inject into the wrong project!)*

## 4. Origin Phase 3 Decision Tree (`GREEN` vs `DELTA_PLAN_LOOP` vs `ESCALATED_MAX_ROUNDS`)

| Condition on `HEAD` | Decision & Heading | Required Origin Action |
| :--- | :--- | :--- |
| Zero missing REQs, zero defects, zero guideline/RCA regressions | **`GREEN`** (`## Audit Verdict — PASS`) | Emit `GREEN — All requirements verified; nothing missing; loop closed.` + hidden `<!-- agm:loop-verdict-json ... -->`, run `agm handoff complete ... --status passed`, archive plan to `.ai-memory/plans/completed/`, **END LOOP**. |
| Concrete gaps/defects found AND `loopRound < maxRounds` | **`DELTA_PLAN_LOOP`** (`## Audit Verdict — CONTINUE`) | Decide if delta fix is warranted; author concise `05-delta-round-<N+1>-goal-instructions.md` citing exact `file:line` gaps + **SAME Origin Return-Address Envelope** (`loopRound = N+1`); emit `CONTINUE` card + hidden JSON; dispatch FIFO to `executorInstanceId`; run `agm confirm-running`; **YIELD**. |
| Gaps remain AND `loopRound >= maxRounds` (default `3`) | **`ESCALATED_MAX_ROUNDS`** (`## Audit Verdict — FAIL`) | Hard anti-infinite-loop stop; emit `FAIL` card with exact unresolved `file:line` gaps + hidden JSON; run `agm handoff complete ... --status failed`; **STOP FOR HUMAN REVIEW**. |

*(Weighted Markdown Rule: NEVER emit visible raw `<<<LOOP_VERDICT_JSON>>>` walls; place machine JSON strictly inside `<!-- agm:loop-verdict-json ... -->`.)*

## 5. Origin Auto-Discovery, Dispatch & `agm confirm-running` Quick Reference

```bash
# 1. Auto-discover Origin, canonical repo root (RCA 902), and target executor health
agm orchestrate whoami --json
git rev-parse --show-toplevel
agm mcp context --include-health --json
agm qe diagnose -i <executorInstanceId>

# 2. Preview & live non-cancelling FIFO dispatch (standard or compact-combine)
agm loop plan-run --planner <originInstanceId> --executor <executorInstanceId> \
  --repo "<canonicalRepoPath>" \
  --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md \
  --conv-mode reuse_latest --dispatch-policy fifo --rounds 3 --dry-run --json
agm handoff send --from <originInstanceId> --to <executorInstanceId> \
  --repo "<canonicalRepoPath>" \
  --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md \
  --format md --json
# Compact / triple-source combine (when user requests "compact" — preserve Return-Address!):
agm orchestrate compact-combine --instance <executorInstanceId> --project "<canonicalRepoPath>" \
  --prompt "/goal [V10 Round 1/3] Execute Plan <NN> via 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md and return verification to <originInstanceId>." \
  --dispatch-policy merge-keep --dry-run --json

# 3. Mandatory 4-source live pickup confirmation (after EVERY dispatch)
agm confirm-running 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md <executorInstanceId> -p "<canonicalRepoPath>" --wait-secs 30 --allow-queued --json
```

> V6 (`02-...-v6.md`), V7 (`02-...-v7.md`, `09-...-v7.md`), V8 (`02-...-v8.md`, `10-...-v8.md`), and V9 (`12-...-v9.md`) remain completely untouched.
