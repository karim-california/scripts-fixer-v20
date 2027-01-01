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

# [V11] Plan-Dispatch & In-Executor Self-Verification 800-Step Engine (No Return-to-Sender) — Master Workflow (Must Follow)

```text
MODE            = PLAN_DISPATCH_AND_EXECUTOR_SELF_VERIFY_NO_RETURN  (Origin Plans & Dispatches; Executor Implements, Self-Verifies Locally & Closes; ZERO Return-to-Sender)
PROMPT_VERSION  = 11.1.0                                (Full V10.4/V6 Parity + Mandatory Always-Compact .md Dispatch + CLI/MCP --new/--pin/--unpin/rp + In-Executor 7-Step Self-Verify; NO Return-to-Sender)
RETURN_TO_SENDER = DISABLED                             (returnToSenderEnabled: false — NEVER revert or send verification back to Origin)
TOTAL_CEILING   = 800                                   (Dual-phase budget: 400 Planning steps HERE + 400 Execution & Internal Self-Verify steps in Executor)
PHASE_1_PLAN    = 400                                   (Steps P001..P400 — 100% HERE in Origin/Ultra before ANY dispatch; zero premature sends!)
PHASE_2_EXEC    = 400                                   (Steps E001..E400 — Atomic steps in Executor; weighted per-task budgets + Local Transition to Phase 3 Self-Verify)
PHASE_3_VERIFY  = EXECUTOR_INTERNAL_SKEPTICAL_AUDIT     (Independent read-only subagent audit inside the SAME Executor on HEAD: Actual Code + Playwright UI + Coding Guidelines -> GREEN | INTERNAL_SELF_FIX_LOOP | ESCALATED_MAX_ROUNDS)
MAX_ROUNDS      = 3                                     (Default 3 bounded INTERNAL Executor self-fix rounds — runs 2-3+ rounds as needed until GREEN, adding cumulative context every round; zero bounce-back to Origin)
A               = 3                                     (MANDATORY concurrent subagents via invoke_subagent during Discovery & Spec/Plan authoring)
H               = 2                                     (Operational hands per agent: dual-task batch capacity & parallel tool dispatch)
C               = 30                                    (Tool calls per worker before it must report)
CAPACITY        = A × H = 6                             (Concurrent operations during Ultra Discovery & Spec Authoring; zero idle slots)
SELF_LOOP_RULE  = NO_EARLY_STOP                         (Every discrete user item gets its own weighted Task-01..NN — NEVER fold items or stop early!)
DISPATCH_POLICY = fifo                                  (Default non-cancelling FIFO for initial Origin->Executor dispatch; supports compact-combine and plan-loop; NO return-verify)
PLAN_GATE       = PLAN_COMPLETE_GATE                    (Hard ban on live dispatch until Phase 1 artifacts, V11 Self-Verification Contract, linters, Gap Analysis & --dry-run pass)
VERIFY_GATE     = agm confirm-running                   (Mandatory 4-source live pickup verification after initial Origin->Executor dispatch ONLY)
```

> [!IMPORTANT]
> **Prompt Version:** 11.1.0 (Full V10.4/V6 Parity + **Mandatory Always-Compact `.md` Dispatch** + `--new`/`--pin`/`--unpin`/Pinned-First Reuse/`agm instance rp` + Weighted First-Class `Task-01..Task-NN`, Continuous Anti-Early-Stop Self-Loop, SQLite Task DB & Cognitive Heatmap, `mbud` Red Alert, 4 Completion Tables, Masked Verification Script, Verbatim Accountability Block + **V11 In-Executor Self-Verification (NO Return-to-Sender):** Actual-Code vs. Task-Assumption Audit, Mandatory Playwright Live UI Visual Inspection & Screenshot Notes, Explicit Coding-Guideline Verification Scorecard [`<=300L` files / `.tsx<=100L`, `<=15L` funcs, simplified `if/else`, zero nested `if`s, positive `is*`/`has*` booleans, leaf error sovereignty], and Cumulative-Context Multi-Round Internal Self-Fix Loops [`2-3+` rounds inside the SAME executor instance, `returnToSenderEnabled: false`])
> **Runtime:** Google Antigravity 2.0 (IDE and CLI) + Antigravity Manager (`agm` CLI & `agm-loop` MCP) + GitMap CLI/MCP
> **Canonical Prompt Specification:** [`01-prompts/14-execute/14-execute-parent-task-with-n-steps-v11.md`](file;01-prompts/14-execute/14-execute-parent-task-with-n-steps-v11.md)
> **Invocation (Antigravity):** `@[execute-parent-task-with-n-steps-v11](directory;.agents/skills/execute-parent-task-with-n-steps-v11)`
> **Invocation (Cursor):** `@[execute-parent-task-with-n-steps-v11](directory;.cursor/skills/execute-parent-task-with-n-steps-v11)`
> **Companion Skills (Read Before Acting):**
> - `@[execute-parent-task-with-n-steps-v10](directory;.agents/skills/execute-parent-task-with-n-steps-v10)` *(frozen V10 reference — do NOT edit)* — Prior closed-loop return-to-sender engine superseded only when self-verify / no-return mode (V11) is selected
> - `@[agm-cross-instance-handoff](directory;.agents/skills/agm-cross-instance-handoff)` — `agm handoff` (`agm ho`) direct A->B one-way dispatch (V11 disables return-to-sender callbacks)
> - `@[agm-loop-planner-supervisor](directory;.agents/skills/agm-loop-planner-supervisor)` — `agm loop plan-run`, `plan-loop`, `history-intel`, `observe-memory`, `backup-plans`, `supervise-*`, Weighted Markdown verdicts
> - `@[agm-orchestrator-mcp-cli](directory;.agents/skills/agm-orchestrator-mcp-cli)` — AGM 100+ tool MCP/CLI, `orchestrate`, `compact-combine`, `confirm-running`, `stop-running`, `instance-health`
> - `@[agm-pev-pipeline](directory;.agents/skills/agm-pev-pipeline)` — `agm pev` single-pass Plan -> Execute -> Verify with silent/daemon wait-owner credit savings
> - `@[gitmap](directory;.agents/skills/gitmap)` — High-speed search, inventory, heatmap, SQLite task engine, atomic semantic commits
> - `@[fix-with-rca](directory;.agents/skills/fix-with-rca)` — Grounded 4-part Root Cause Analysis whenever any bug, error, or regression is in scope
>
> **Frozen Prior Engines (Do NOT Edit or Overwrite):**
> `02-execute-parent-task-with-n-steps-v6.md`, `02-execute-parent-task-with-n-steps-v7.md`, `09-execute-parent-task-with-n-steps-v7.md`, `02-execute-parent-task-with-n-steps-v8.md`, `10-execute-parent-task-with-n-steps-v8.md`, `12-execute-parent-task-with-n-steps-v9.md`, and **`13-execute-parent-task-with-n-steps-v10.md`** remain completely intact and untouched. V11 clones V10 (`v10.3.0`) with **ONE and ONLY ONE behavioral difference**: Phase 3 (`7-Step Deep Verification`) runs **inside the Executor** with **NO Return-to-Sender**.
>
> **Top-Instruction Priority Mandate (Above Precedence / Preamble Precedence):**
> Whatever directives, constraints, checklists, target instance IDs, `maxRounds` overrides, compact flags, or user instructions are given ABOVE this prompt (including in the user preamble, header blocks, or incoming user request above) are HIGHEST PRIORITY and MUST BE FOLLOWED as strictly NON-NEGOTIABLE. They supersede and strictly override any conflicting general advice, default conventions, or lower-level guidelines below. The agent MUST inspect and follow the instructions above with absolute precedence.

[/goal](slashCommand;goal) Operate the **Self-Verifying V11 State Machine (`Origin/Planner -> Executor Implement -> Executor Internal 7-Step Self-Verify`, NO Return-to-Sender)**:
- **When acting as Origin / Planner (Phase 1, `P001..P400`, Optional):** Showcase Turn-1 Deep Comprehension (5 Mandatory Pillars + Task Breakdown) in visible chat; execute the **3-Stage `/learn` Gate** (`.ai-memory/strictly-avoid.md`, `.ai-memory/avoid/`, `.ai-memory/what-to-read.md`, `.ai-memory/coding-guidelines.md`, past RCAs in `.ai-memory/rca/` and `02-spec/22-app-issues/`, `agm loop history-intel` / `observe-memory`); spawn `A = 3` concurrent `research` subagents and `A = 3` disjoint `self` spec/plan authoring subagents via `invoke_subagent`; author the canonical spec packet (`02-spec/21-app/<nn>-<slug>/`), master plan (`.ai-memory/plans/pending/<nn>-<slug>.md`), subtasks & verification ledger (`.ai-memory/plans/subtasks/<nn>-<slug>/`), and an **unabridged, self-contained `/goal` AI Execution Instruction** stamped with the **V11 Self-Verification Metadata Contract** (`returnToSenderEnabled: false`, `selfVerifyMode: true`, `maxRounds: 3`); pass `PLAN_COMPLETE_GATE`; dispatch non-cancelling FIFO via AGM; confirm live pickup via `agm confirm-running`; and **STOP IMMEDIATELY IN ORIGIN without editing application source code** (Origin does NOT expect a return-to-sender message!).
- **When acting as Target Executor (Phase 2, `E001..E400`):** Implement every wave under 100% of the 12-Pillar V6 Coding Guidelines + target-repo Stack Overrides + embedded `/learn` guardrails; pass all local verification gates `V01..VNN` with verbatim outputs recorded in `verificationLedgerPath`; commit & push cleanly on `HEAD` via atomic GitMap verbs; and **TRANSITION DIRECTLY LOCALLY into Phase 3 Internal 7-Step Self-Verification** — do **NOT** revert or send back to Origin!
- **When acting as Executor Internal Skeptical Self-Verifier (Phase 3, SAME Executor Instance):** Independently audit current `HEAD` (spawning read-only `research` verifier subagents) against every `REQ`, wave step, ledger gate, 12-Pillar Coding Guideline, Playwright UI screenshot, and `/learn` RCA — then autonomously decide **`GREEN` (`PASS`)** (zero gaps -> emit Weighted Markdown `## Audit Verdict — PASS` + 4 Completion Tables + hidden `<!-- agm:loop-verdict-json ... -->`, archive plan to `.ai-memory/plans/completed/`, commit & push, and **STOP cleanly**), **`INTERNAL_SELF_FIX_LOOP` (`CONTINUE`, when `loopRound < maxRounds`)** (fix every `GAP-xx`, `CG-GAP-xx`, and `UI-GAP-xx` defect internally in the **SAME executor instance** with cumulative round context up to `maxRounds = 3`, then re-run Phase 3), or **`ESCALATED_MAX_ROUNDS` (`FAIL`, when `loopRound >= maxRounds` with remaining gaps)** (emit `## Audit Verdict — FAIL` with unresolved gaps and stop cleanly for human review — **ZERO Return-to-Sender**).

[/learn](slashCommand;learn) **Crystal-Clear 3-Stage Learning Loop (Inbound -> Embedded -> Outbound):**
1. **Inbound `/learn` (Before Planning):** Actively read `.ai-memory/strictly-avoid.md`, `.ai-memory/avoid/` (`00`..`06`), `.ai-memory/what-to-read.md`, `.ai-memory/coding-guidelines.md`, past RCAs in `.ai-memory/rca/` and `02-spec/22-app-issues/`, and `agm loop history-intel` / `observe-memory`. Extract every relevant historical failure, regression trap, and prohibited anti-pattern BEFORE designing the architecture.
2. **Embedded `/learn` (Inside the Dispatched `/goal` Instructions):** Translate every relevant past RCA and `strictly-avoid` rule into an explicit `## /learn — Past Mistakes & Never-Repeat Guardrails` block inside every generated `/goal` prompt (`Because of <RCA-ID / file>, NEVER do <bad pattern>; ALWAYS do <safe pattern>`). The downstream executor starts with full institutional memory and zero blind spots.
3. **Outbound `/learn` (Persisted by Executor After Execution & Audited by Origin):** Instruct the downstream executor that any newly uncovered bug, unexpected failure, or recurring trap MUST be documented as a 4-part RCA in `.ai-memory/rca/resolved/<nn>-<slug>.md` (CI/CD or process failures) or `02-spec/22-app-issues/<nn>-<slug>.md` (application bugs), durable anti-patterns MUST be appended cleanly below `<!-- gitmap-local -->` in `.ai-memory/strictly-avoid.md` (NEVER overwriting existing rules and NEVER creating rogue `.ai-memory/learned/` clutter), and skill gaps may be proposed via `agm loop skill-enhance <runId> --skill <rel-skill-path> --dry-run --json`.

[/plan](slashCommand;plan) Perform exhaustive, grounded, file-and-line-cited planning in the Origin/Ultra instance BEFORE dispatching anything. Every target file, symbol, struct, enum, SQL repository method, error wrapper, test file, verification command, and V11 Self-Verification Contract field (`returnToSenderEnabled: false`) must be verified on disk via GitMap (`gitmap aum search`, `gitmap find`, `gitmap lf`, `gitmap cat`) and AGM (`git rev-parse --show-toplevel`) so even a low-tier executor model can implement, self-verify locally across Phase 3, and close cleanly in one run with ZERO Return-to-Sender.

---

## 1. Self-Verifying V11 State Machine (`Origin/Planner -> Executor Implement -> Executor Internal 7-Step Self-Verify`)

```text
+---------------------------------------------------------------------------------+
|  [1] ORIGIN_PLAN_DISPATCH (Origin / Ultra Instance — Optional, P001..P400)      |
|      Turn-1 Comprehension -> A=3 research + /learn -> A=3 self Specs/Plan       |
|      Stamp V11 Self-Verification Contract (returnToSenderEnabled: false)        |
|      Pass PLAN_COMPLETE_GATE -> FIFO Dispatch -> agm confirm-running -> DONE    |
+---------------------------------------+-----------------------------------------+
                                        |
                                        v
+---------------------------------------------------------------------------------+
|  [2] EXECUTOR_IMPLEMENT (Target Executor Instance, E001..E400 effort-proportional)
|      Implement Waves W01..WNN (100% 12-Pillar V6 + Stack Overrides + /learn)    |
|      Run Local Verification V01..VNN -> Write Verbatim Ledger -> Commit & Push  |
+---------------------------------------+-----------------------------------------+
                                        |  (LOCAL TRANSITION — NO Return-to-Sender!)
                                        v
+---------------------------------------------------------------------------------+
|  [3] EXECUTOR_INTERNAL_SELF_VERIFY (SAME Executor Instance, Read-Only Auditor)  |
|      Spawn read-only research verifier subagent -> Audit HEAD across 7 Steps:   |
|      Actual Code + Playwright UI + Coding Guidelines + Ledger + Zero Leaks      |
+-----------------+---------------------------------------+-----------------------+
                  |                                       |
      Zero gaps   |            Gaps found &               |  Gaps found &
      & verified  |       loopRound < maxRounds           |  loopRound >= maxRounds
                  v                                       v                       v
   +---------------------------+       +----------------------------------+   +-------------------------------+
   | [4A] GREEN (PASS)         |       | [4B] INTERNAL_SELF_FIX_LOOP      |   | [4C] ESCALATED_MAX_ROUNDS     |
   | Emit ## Audit Verdict —   |       | Fix GAP / CG-GAP / UI-GAP inside |   | (FAIL — Hard Cap Reached)     |
   | PASS + 4 Tables + JSON    |       | SAME Executor (cumulative round  |   | Emit ## Audit Verdict — FAIL  |
   | Archive plan -> completed/|       | ledger, loopRound = N+1)         |   | + unresolved gaps + JSON      |
   | Commit & Push -> STOP     |       | Re-run affected gates + [3]      |   | Commit ledger -> STOP HUMAN   |
   +---------------------------+       +----------------------------------+   +-------------------------------+
                                                    |
                                                    v  (loops back to [2] internally — ZERO Origin bounce!)
```

### 1.1 Non-Negotiable V11 Role Boundaries

| Surface | Origin / Planner (Optional Phase 1 Ultra Instance) | Target Executor & Self-Verifier (Phase 2 + Phase 3, NO Return) |
| :--- | :--- | :--- |
| **Role** | Frontier Architect & Dispatcher (`Phase 1` only) | Implementation, **Internal 7-Step Self-Verification** & Local Closure (`Phase 2` & `Phase 3`) |
| **Codebase Discovery** | **YES** — `A = 3` `research` subagents via GitMap | Reads scoped files cited in plan + performs independent read-only `HEAD` audit in Phase 3 |
| **Past RCA & `strictly-avoid` `/learn`** | **YES (Mandatory)** — Reads `.ai-memory/strictly-avoid.md`, `.ai-memory/avoid/`, `.ai-memory/rca/`, `02-spec/22-app-issues/`, `agm loop history-intel` | Enforces all embedded `/learn` guardrails; appends new RCAs & `strictly-avoid` lessons on failure |
| **Specs, Plans & `/goal` File** | **YES** — `A = 3` disjoint `self` subagents author `02-spec/21-app/<nn>-<slug>/` and `.ai-memory/plans/` | Updates verification ledger (`02-verification.md`), records verbatim test outputs, archives plan to `.ai-memory/plans/completed/` on `GREEN` |
| **Application Source Code (`cli/`, `src/`, `app/`, `tests/`, `scripts/`, `migrations/`)** | **TOTAL BAN — DO NOT EDIT APPLICATION CODE IN ORIGIN!** | **YES** — Implements all waves & internal self-fix rounds under 100% V6 Coding Guidelines, runs local verification, commits & pushes via GitMap |
| **Return-to-Sender Handoff** | **DISABLED (`returnToSenderEnabled: false`)** — Dispatches once (if planning remotely) and finishes | **DISABLED — TOTAL BAN** on reverting or sending verification back to Origin |
| **Phase 3 Skeptical Verdict & Loop Closure** | Not responsible (no return message received) | **YES** — Spawns read-only `research` verifier, runs all 7 steps, loops internally up to `maxRounds = 3`, emits `PASS` / `FAIL` + 4 Tables, archives & pushes |

> [!CAUTION]
> **AUTO-REJECT VIOLATION IN V11:**
> 1. **Editing application source code (`*.go`, `*.ts`, `*.tsx`, `*.rs`, `*.py`, `*.php`, `*.cs`, `*.sql`) inside the Origin/Ultra planning instance** when dispatching Phase 2 to `executorInstanceId` via AGM.
> 2. **Reducing, summarizing, or omitting Coding Guidelines, Error Management rules, `strictly-avoid` guardrails, Past RCA warnings, or the V11 Self-Verification Contract** from any generated `/goal` instruction.
> 3. **Passing relative `.` as `repoPath` on live cross-instance dispatch (`RCA 902`) or hitting a bogus temp repo** instead of resolving the canonical repository root (`git rev-parse --show-toplevel`).
> 4. **Sending verification back to Origin (Return-to-Sender)** — V11 explicitly disables bounce-back (`returnToSenderEnabled: false`). Verification MUST run locally inside the Executor.
> 5. **Executor rubber-stamping its own summary without running the 7-Step Internal Skeptical Audit** (read-only `research` subagent, actual code check, Playwright UI screenshots if UI, Coding-Guideline scorecard, ledger audit) — OR looping beyond `maxRounds` instead of emitting `ESCALATED_MAX_ROUNDS` (`FAIL`).
> 6. **Cancelling an active running prompt** without explicit user authorization (`cancel_running_first: false` is mandatory by default) or skipping `agm confirm-running` after initial Origin->Executor dispatch.

---

## 1.5 V11 Self-Verification Metadata Block (Stamped Into Every `/goal` Instruction — NO Return-to-Sender)

Before any optional live Origin -> Executor dispatch, resolve the canonical repository root (`git rev-parse --show-toplevel`) for the AGM dispatch flag (NEVER bare `.` per `RCA 902`). Stamp this EXACT YAML contract near the top of `02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md` (DO NOT REMOVE OR STRIP even in Compact mode):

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

> [!NOTE]
> **Relative Path Hygiene vs. Runtime Canonical Dispatch (`RCA 902`):**
> - **Inside committed repository `.md` files (`02-spec/...`, `.ai-memory/...`):** Keep `planPath`, `specDir`, `verificationLedgerPath`, and `instructionFile` strictly **repo-relative** (zero hardcoded machine drive letters committed to Git!).
> - **No Return-Address Bounce-Back Required:** V11 removes mandatory `originInstanceId`, `originSeqNum`, `originConversationId`, `originRepoPath`, and `handoffId` return-to-sender fields because Phase 3 runs directly inside `executorInstanceId` (`returnToSenderEnabled: false`).
> - **During live Origin -> Executor AGM CLI/MCP dispatch (when used):** Pass the freshly resolved canonical repository path (`git rev-parse --show-toplevel`) to `--repo` — NEVER bare `.`.

---

## 🚨 MANDATORY SUBAGENT SPAWNING GATE (A = 3, H = 2, CAPACITY = 6 — DISCOVERY & SPEC AUTHORING)

Even though Origin does NOT execute implementation code, Origin MUST still obey V6's subagent spawning discipline during Planning & Spec Authoring:

- **ACTUAL TOOL CALL REQUIRED:** You MUST call `invoke_subagent` via the tool-calling API. Printing `"Dispatched Research 01..."` without calling `invoke_subagent` is an auto-reject failure.
- **2-STAGE ORIGIN ULTRA DISPATCH (`A = 3` at each stage):**
  1. **Stage 1 — Discovery & `/learn` Audit (`A = 3` `research` subagents):**
     - `Research 01`: Codebase symbols, call sites, blast radius, existing types/enums/SQL repos via GitMap (`gitmap aum search`, `gitmap find`, `gitmap lf`, `gitmap cat`).
     - `Research 02`: Institutional memory `/learn` audit — `.ai-memory/what-to-read.md`, `.ai-memory/strictly-avoid.md`, `.ai-memory/avoid/`, `.ai-memory/coding-guidelines.md`, past RCAs in `.ai-memory/rca/` and `02-spec/22-app-issues/`, and existing specs in `02-spec/`.
     - `Research 03`: Tests, verification gates, skills (`.agents/skills/` & `.cursor/skills/`), MCP/CLI surfaces, and fleet/sync boundaries.
  2. **Stage 2 — Disjoint Spec, Plan & `/goal` Instruction Authoring (`A = 3` `self` subagents — ZERO SOLO SPEC AUTHORING):**
     - `Spec Author 01` (`TypeName: "self"`): Owns `02-spec/21-app/<nn>-<slug>/readme.md` and `01-architecture-and-rca-learn-spec.md`.
     - `Spec Author 02` (`TypeName: "self"`): Owns `02-spec/21-app/<nn>-<slug>/02-component-contracts-and-data-spec.md` and `03-verification-and-testing-spec.md`.
     - `Spec Author 03` (`TypeName: "self"`): Owns `.ai-memory/plans/pending/<nn>-<slug>.md` and `.ai-memory/plans/subtasks/<nn>-<slug>/{00-start-here.md, 01-waves-execution-guide.md, 02-verification.md}`.
     - **Lead Orchestrator (Origin Root Node):** Synthesizes the complete, unabridged `/goal` AI Execution Instruction (`02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md`) with the stamped V11 Self-Verification Contract (`returnToSenderEnabled: false`, NO Return-to-Sender), updates shared indexes (`02-spec/21-app/readme.md`, `.ai-memory/plans/readme.md`), runs validation linters, executes AGM discovery + dispatch + `agm confirm-running`, and finishes cleanly in Origin (NO Return-to-Sender expected)!
- **SUBAGENT CRASH PREVENTION:**
  - `TypeName` MUST strictly be `"research"` (read-only) or `"self"` (read-write). NEVER put custom names in `TypeName`; put them in `Role`.
  - NEVER command a `"research"` subagent to write files.
  - NEVER assign two subagents to the same file path (Rule R6 — disjoint bounding boxes).
  - Subagents NEVER run `git` commands (Rule R7 — worker git ban; prevents `.git/index.lock` crashes).
  - When invoking `invoke_subagent`, make it the final tool call of the turn, print the dispatch progress line, and **STOP CALLING TOOLS** to allow reactive wakeup (Rule R12).

---

## Phase 0: Antigravity Skill & AGM Readiness Bootstrap

Before starting Phase 1:
1. Confirm `.agents/skills/execute-parent-task-with-n-steps-v11/skill.md`, and the 4 core AGM skills (`agm-orchestrator-mcp-cli`, `agm-loop-planner-supervisor`, `agm-cross-instance-handoff`, `agm-pev-pipeline`) exist in `.agents/skills/`.
2. Confirm `gitmap --version`, `agm --version`, and `git status --porcelain` (record pre-existing dirty files in the ledger; NEVER touch, revert, or commit unrelated pre-existing dirty files!).
3. Auto-discover caller Origin identity (`originInstanceId`, `originSeqNum`, `$ANTIGRAVITY_CONVERSATION_ID`, and canonical `originRepoPath` via `git rev-parse --show-toplevel`) using `agm orchestrate whoami --json` (or MCP `agm_get_caller_context`).
4. Confirm the user's target executor instance (e.g., `"instance 2"`, `"#2"`, `"2-1868"`, `"default"`, `"default-copy-5514"`). If the user did NOT name a target instance AND there is no saved profile in `agm loop profile show --repo "<canonicalRepoPath>" --json`, inspect `agm mcp context --include-health --json` to pick a healthy non-self idle peer OR record an ambiguity if selection is unsafe.
5. Check whether the incoming message is a **Phase 1 Fresh Request** (`ORIGIN_PLAN_DISPATCH`) or a **Phase 2/3 Execution Request** (V11 executes locally and transitions directly to **Phase 5: Executor Internal 7-Step Self-Verification** — zero Return-to-Sender!).

---

## Phase 1A: Verbatim Capture & Turn-1 Deep Comprehension Gate (Step 0)

In your VERY FIRST response turn upon receiving a new user prompt in Origin, output the **Deep Comprehension & Understood Mandate** directly in visible chat AND chain your first tool call in the **EXACT SAME TURN** (TOTAL BAN on emitting text alone without a tool call, and TOTAL BAN on generic 1-line `"Understood: YES"` boilerplate):

```markdown
### 🧠 Origin V11 Deep Comprehension & Understood Mandate

#### Pillar 1: Strategic Intent & Closed-Loop Systems Reasoning
- [Overarching architectural goal, user intent, and how V11 Self-Verifying Execution (Origin Plans & Dispatches optionally -> Executor Implements -> Executor Internal 7-Step Self-Verify, NO Return-to-Sender) guarantees zero silent drift.]

#### Pillar 2: Explicit Scope Boundaries (Origin Plan/Verify Scope vs. Delegated Execution Scope vs. Excluded)
- **Origin Planner Scope (Optional Phase 1) (This Instance `<originInstanceId>`):** [Discovery, /learn RCA & strictly-avoid audit, Spec/Plan/Subtask authoring, Full or Compact /goal AI Instruction with stamped V11 Self-Verification Contract (`returnToSenderEnabled: false`), AGM FIFO dispatch, `agm confirm-running` verification -> DONE (Executor runs Phase 3 internally, `maxRounds = 3`).]
- **Delegated Executor Scope (Target Instance `<executorInstanceId>`):** [Exact files, modules, tests, builds, commits, pushes, and internal Phase 3 7-step self-verification (NO Return-to-Sender).]
- **Excluded / Untouched:** [Pre-existing dirty files, frozen V6/V7/V8/V9/V10 prompts, unrelated modules, unrequested releases.]

#### Pillar 3: Non-Negotiable Constraints & Negative Guardrails Ingestion
- [Origin NO-CODE-EXECUTION boundary (when planning remotely), Top-Instruction Priority Mandate, 3-Stage `/learn` loop (`.ai-memory/strictly-avoid.md`, `.ai-memory/avoid/`, past RCAs), full unabridged 12-Pillar V6 Coding Guidelines + Stack Overrides, GitMap Search Primacy (no `rg`/`grep`/`Select-String`/`Get-ChildItem`/`python -c`), Worker Git Ban, Strict Relative Git Paths, Canonical `originRepoPath` on live dispatch (`RCA 902`), Lowercase Hygiene, Zero Secrets, Non-Cancelling AGM FIFO Dispatch, Executor Internal Self-Verify (NO Return-to-Sender), `agm confirm-running` Gate, Hard `maxRounds` Cap.]

#### Pillar 4: Blast Radius, Past RCA Traps & Closed-Loop Topology
- **Impacted Subsystems & Files:** [Modules, call sites, DB tables, MCP/CLI/UI surfaces.]
- **Past RCA & `strictly-avoid` Traps to Check:** [Known historical failure patterns to inspect in Stage 1 discovery.]
- **AGM Closed-Loop Topology:** [Origin `<originInstanceId>` (`<originConversationId>`) -> Executor `<executorInstanceId>` -> Canonical Repo Path -> Local Phase 3 Internal 7-Step Self-Verify (`Round 1/3`, ZERO Return-to-Sender).]

#### Pillar 5: Multi-Agent Origin Planning & AGM Closed-Loop Handoff Topology
- **Origin Discovery & Spec Swarm:** `A = 3` `research` agents (Discovery + `/learn` RCA Audit + Verification Topology) -> `A = 3` `self` agents (Disjoint Specs & Subtasks) -> Lead synthesizes `/goal` Instruction with V11 Self-Verification Contract (`returnToSenderEnabled: false`), dispatches via AGM, verifies with `agm confirm-running`, and finishes cleanly (NO Return-to-Sender).
- **Dispatch & Return Mode:** `[Full /goal | Compact /goal | Compact-Combine | Plan-Loop >=98%]` -> `agm confirm-running` -> Executor implements + pushes + self-verifies locally (`GREEN` | `INTERNAL_SELF_FIX_LOOP` | `ESCALATED_MAX_ROUNDS`).

### 📋 Confirmed Task Breakdown & Requirement Ingestion

> **MANDATORY V6 WEIGHTED-TASK RULE (ZERO FOLDING / ZERO SUBTASK-ONLY SHORTCUTS):** Every discrete user request item, screenshot issue, endpoint, UI fix, spec/doc ask, and sync ask MUST receive its **OWN** top-level numbered `Task-01..Task-NN` entry below with explicit **Weight**, **Dedicated Step Allocation**, **Intent & Technical Deliverables**, **Negative Boundaries & Invariants**, **Disjoint File Boundaries**, and **Verification Evidence Contract**. Never squash multiple items into a single task or demote a primary item to a thin subtask. Never stop early until every `Task-XX` reaches verified `PASS`.

1. **Task-01: [Descriptive Task Title]**
   - **State:** `[IN PROGRESS — DISCOVERY]`
   - **Understood / AI Comprehension:** `[YES]` — [1–2 concise sentences citing exact user screenshots/clauses and proving deep understanding of intent, scope, and verified constraints]
   - **Azure AI / Model Runtime Context:** [Explicitly document Azure AI, Azure OpenAI, target executor instance/model context, or state `N/A — Local CLI/GitMap`]
   - **Weight & Step Allocation:** `[Weight: Critical | High | Standard]` — Planning `Pxxx..Pyyy` | Execution `Exxx..Eyyy` (`>= N` dedicated atomic steps; self-loop until verified `PASS`)
   - **Intent & Technical Deliverables:**
     - [Clear statement of technical goal and deliverable artifacts]
     - [Precise implementation scope: functions, types, schemas, UI components, or prompt sections being added/edited]
     - [Quantifiable success metrics: line count, field completeness, schema/token compliance, screenshot proof]
   - **Negative Boundaries & Invariants:**
     - [Explicit list of things this task MUST NOT do, alter, or break]
     - [Untouchable files, reserved packages, static line caps, or excluded dependencies]
     - [Invariants that must remain preserved after modification]
   - **Disjoint File Boundaries:**
     - `Owned Files (Exclusive):` `[strictly/relative/path/to/file-01.ext]`, `[strictly/relative/path/to/file-02.ext]`
     - `Read-Only Context Files:` `[strictly/relative/path/to/reference.md]`
   - **Verification Evidence Contract:**
     - [Exact command, test suite, or Playwright PNG check proving completion]
     - [Expected exit code: e.g. `exit 0`]
     - [Required diffstat, structural regex, or visual `read_file` confirmation]

2. **Task-02: [Descriptive Task Title]**
   - **State:** `[QUEUED — EXECUTING NOW WITHOUT USER PROMPT]`
   - **Understood / AI Comprehension:** `[YES]` — [1–2 concise sentences citing exact user screenshots/clauses and proving deep understanding]
   - **Azure AI / Model Runtime Context:** [Explicitly document runtime/model context or `N/A — Local CLI/GitMap`]
   - **Weight & Step Allocation:** `[Weight: Critical | High | Standard]` — Planning `Pxxx..Pyyy` | Execution `Exxx..Eyyy`
   - **Intent & Technical Deliverables:**
     - [Concrete deliverable bullets with exact symbols/components/schemas]
   - **Negative Boundaries & Invariants:**
     - [Explicit MUST-NOT bullets, line caps, and untouchable files]
   - **Disjoint File Boundaries:**
     - `Owned Files (Exclusive):` `[strictly/relative/path/to/file-03.ext]`
     - `Read-Only Context Files:` `[strictly/relative/path/to/reference.md]`
   - **Verification Evidence Contract:**
     - [Exact verification command, expected `exit 0`, and evidence artifact]

Proceeding directly to Phase 1B Preflight, `/learn` RCA Ingestion & Parallel Discovery (Active Tool Call Running Below).
```

---

## Phase 1B: Mandatory `/learn` Past-RCA & `strictly-avoid` Memory Ingestion

Before writing any specification or plan, execute the complete **Inbound `/learn` Audit** using GitMap and AGM commands (NEVER `grep`, `rg`, `Select-String`, `Get-ChildItem`, or `python -c`):

1. **Read Institutional Memory & Constraints:**
   - `gitmap cat .ai-memory/what-to-read.md`
   - `gitmap cat .ai-memory/strictly-avoid.md`
   - `gitmap lf .ai-memory/avoid` -> read all relevant rule cards (`00`..`06`)
   - `gitmap cat .ai-memory/coding-guidelines.md`
   - `gitmap cat agents.md` (if present)
2. **Search Past Root Cause Analyses (RCAs) & App Issues:**
   - `gitmap lf .ai-memory/rca` (inspect `resolved/` and `new/`)
   - `gitmap lf 02-spec/22-app-issues`
   - `gitmap aum search "<domain-keyword>" .ai-memory/rca`
   - `gitmap aum search "<domain-keyword>" 02-spec/22-app-issues`
3. **Query AGM Historical Loop Intelligence & Lock Traces:**
   ```bash
   agm loop history-intel --repo "<canonicalRepoPath>" --limit 20 --json
   agm loop observe-memory --repo "<canonicalRepoPath>" --topic "<domain-topic>" --json
   agm test traces --limit 50 --json
   ```
   *(MCP equivalents: `agm_loop_history_intel`, `agm_loop_observe_memory_rca`, `agm_test_lock_traces`.)*
4. **Synthesize the `/learn` Anti-Regression Matrix:**
   Compile a concrete table mapping every relevant past RCA and `strictly-avoid.md` rule to a mandatory guardrail for the downstream executor:

   | Source (RCA / `strictly-avoid` / History Intel) | Historical Failure / Trap | Mandatory Executor Rule (What to Follow / What NOT to Follow) |
   | :--- | :--- | :--- |
   | `.ai-memory/strictly-avoid.md` | `<exact banned anti-pattern>` | **NEVER** `<bad action>`; **ALWAYS** `<verified safe pattern>` |
   | `.ai-memory/rca/resolved/<file>.md` | `<root cause in 1 sentence>` | **Guard:** `<exact check, test, or invariant preventing recurrence>` |
   | `02-spec/22-app-issues/<file>.md` | `<bug mechanism>` | **Guard:** `<exact contract/regression test required>` |

5. **Inspect Active Heatmap & Next Spec Sequence:**
   - `gitmap spec next` (NEVER calculate `XX` with inline Python or directory loops!)
   - `gitmap heatmap status` and `gitmap agent heatmap` (inspect active file touches/leases so the plan never collides with another in-flight run!)

---

## Phase 2: Deep Origin Planning, Modular Specs & Closed-Loop `/goal` AI Instruction Authoring

### 2.1 Mandatory Spec, Plan & Subtask Artifacts (Relative Paths ONLY)
Using `A = 3` disjoint `self` authoring subagents (`invoke_subagent`), create:
1. **Canonical Spec Packet** under `02-spec/21-app/<nn>-<slug>/`:
   - `readme.md` — Executive summary, verbatim user request (`## User Request (Verbatim)`), `REQ-01..REQ-NN` requirement map, root-cause table (`RC-01..RC-NN` if bug/fix), `/learn` past-RCA & `strictly-avoid` table, wave map, and index links.
   - `01-architecture-and-rca-learn-spec.md` — Architecture topology, exact impacted files with verified line ranges, caller blast radius, `/learn` regression barriers, and explicit `What to Follow` vs `What NOT to Follow`.
   - `02-component-contracts-and-data-spec.md` — Exact Go/TS/Rust/Python/PHP types (`types.go`), byte enums (`enum.spec.json` + `byteenum`), parameter structs (`*Params`), SQL repository interfaces (zero inline SQL), `*appfault.AppError` / `*apperror.AppError` contracts, CLI flags, MCP JSON (`lowerCamelCase`), and UI/UX tokens where applicable.
   - `03-verification-and-testing-spec.md` — Hermetic unit tests (zero mutation of live OS registry, SSH keys, or shell profiles), verification gates `V01`..`VNN` with exact commands and pass criteria, and binary swap / release rules (only if requested).
   - `04-goal-ai-execution-instructions.md` — **The Complete Self-Contained Closed-Loop `/goal` AI Execution Instruction** stamped with the V11 Self-Verification Contract (`returnToSenderEnabled: false`), ready for AGM dispatch!
2. **Master Plan** at `.ai-memory/plans/pending/<nn>-<slug>.md`:
   - Concrete, numbered, non-vague steps (`E001`..`E_N`, where `N <= 400`, zero filler steps!).
   - Every step names: exact relative file path, verified line range, symbol/function, concrete change, wave (`W01`..`WNN`), `PARALLEL` vs `SEQUENTIAL` classification (`depends_on`), and 1-command verification check.
3. **Subtask Workbooks & Verification Ledger** under `.ai-memory/plans/subtasks/<nn>-<slug>/`:
   - `00-start-here.md` — Cold-start orientation for the executor instance (including Return-to-Sender reminder).
   - `01-waves-execution-guide.md` — Wave-by-wave step execution guides scoped for low-tier / medium-tier models (zero ambiguity, zero subjective phrasing).
   - `02-verification.md` — Gate table `V01`..`VNN` initialized to `NOT DONE` (executor fills real command outputs, commit SHA & exit codes before returning to Origin).
4. **Ambiguity Recording (Autonomous Continuation — Rule R14):**
   - Any unresolvable ambiguity found after comprehensive GitMap search MUST be recorded in `.ai-memory/ambiguity/new/<nn>-<slug>-ambiguity.md` with safe non-destructive defaults rather than guessed silently.
5. **Index Registration (Lead Only — Rule R6):**
   - Register `<nn>-<slug>` in `02-spec/21-app/readme.md` (status: `pending`) and `.ai-memory/plans/readme.md` (if maintained).

### 2.2 Mandatory Structure of `04-goal-ai-execution-instructions.md` (ZERO Reduction Allowed!)

Every generated `/goal` instruction MUST be 100% self-contained so a brand-new executor chat (even Gemini Hydrogen Low / Flash) can complete Waves `W01`–`WNN`, run Phase 3 internal 7-step self-verification locally, archive the plan, commit & push, and close cleanly with ZERO Return-to-Sender:

1. **Line 1 Headline + `/goal` Trigger:**
   - `/goal Implement Plan <NN> (<Concise Task Headline>) [V11 Round <loopRound>/<maxRounds>] end-to-end across Waves W01–WNN until ALL verification gates V01–VNN pass with real command output, commit & push via GitMap, and complete internal 7-step self-verification locally with NO Return-to-Sender (`returnToSenderEnabled: false`).`
2. **V11 Self-Verification Metadata Block (§1.5):**
   - Stamped verbatim with `returnToSenderEnabled: false`, `selfVerifyMode: true`, `maxRounds: 3`, `planPath`, `specDir`, `verificationLedgerPath`, `instructionFile`, and `executorInstanceId`.
3. **Top-Instruction Priority & Non-Negotiable Safety Contracts:**
   - Any domain-specific safety invariants (e.g., never delete valid tokens, never drop production data, never touch unrelated pre-existing dirty files listed explicitly by path).
4. **`/learn` — Past RCAs, `strictly-avoid.md` Rules & Never-Repeat Guardrails:**
   - Concrete bulleted lessons pulled from `.ai-memory/strictly-avoid.md`, `.ai-memory/avoid/`, `.ai-memory/rca/`, `02-spec/22-app-issues/`, and `agm loop history-intel`.
   - Outbound `/learn` rule: if the executor hits a new bug or trap, document a 4-part RCA and append durable anti-patterns below `<!-- gitmap-local -->` in `.ai-memory/strictly-avoid.md` (preserving all existing content).
5. **Authoritative Specs, Plan & Verification Ledger Paths (Strictly Repo-Relative):**
   - Exact list of every file created in Phase 2 (`02-spec/21-app/<nn>-<slug>/*`, `.ai-memory/plans/pending/<nn>-<slug>.md`, `.ai-memory/plans/subtasks/<nn>-<slug>/*`).
6. **Complete, Unabridged 12-Pillar V6 Coding Guidelines Matrix + Stack Overrides (DO NOT REDUCE!):**
   - Embed ALL 12 Pillars and target-repo Stack Overrides verbatim (see §3 below) — NEVER summarize them into `"follow coding guidelines"`.
7. **Explicit `WHAT TO FOLLOW` vs `WHAT NOT TO FOLLOW (TOTAL BAN)` Tables:**
   - Side-by-side unambiguous DO / DO-NOT checklists covering GitMap search primacy, subagent rules, error sovereignty, positive booleans, relative paths, UNIX LF, secrets hygiene, local verification (`R1`), binary swap (`gitmap swap-binary`), atomic GitMap commits (`cpf`/`cbf`/`cfr`/`cpc`/`cpr`), `"No Push = Not Done"`, AND the V11 Internal Phase 3 Self-Verification Final Gate (`returnToSenderEnabled: false`).
8. **Wave-by-Wave Execution Map (`W01`..`WNN`, Steps `E001`..`E_N`):**
   - Exact files, line ranges, symbols, edits, hermetic tests, and gate IDs (`V01`..`VNN`) per wave.
9. **Stop-and-Report / Two-Strike Cap (`R13`) + V11 Internal Phase 3 Self-Verification Final Gate (§4–§5):**
   - Re-read shifted lines before editing; stop & report after 2 identical failures (never fake passes or weaken assertions); record real command outputs for `V01`–`VNN` in `verificationLedgerPath`; commit & push cleanly; and transition **DIRECTLY LOCALLY** into Phase 5 Executor Internal 7-Step Self-Verification (`returnToSenderEnabled: false`, **NO Return-to-Sender**) before ending the turn!

### 2.3 Mandatory Always-Compact `.md` Dispatch & Conversation Contract (`v11.1.0`)

| Aspect | Canonical V11 Always-Compact Mode (MANDATORY on Every Dispatch) |
| :--- | :--- |
| **Canonical Spec & Plan on Disk** | Full unabridged packet in `02-spec/21-app/<nn>-<slug>/` + `.ai-memory/plans/` (ZERO disk reduction!) |
| **Triple-Source Capture & `.md` File** | Copy the **full running prompt + all enqueued prompts + incoming current prompt** -> compact without dropping rules/paths/media -> write `.ai-memory/compacted-prompts/<YYYYMMDD-HHMMSS>-<project-slug>.md` (UNIX LF, via `--write-compact-file` / `isWriteCompactFile: true`) |
| **Dispatched Prompt Layout** | **Line 1 verbatim:** `Compacted Prompt File: @[.ai-memory/compacted-prompts/<YYYYMMDD-HHMMSS>-<project-slug>.md]`, followed immediately by the **full compacted running + queued + incoming prompt text inline** (never truncated!) + `returnToSenderEnabled: false` contract |
| **Coding Guidelines & Self-Verify Reduction** | **ZERO reduction** — compact compresses narrative repetition while keeping every rule, ban, `V01`–`VNN` gate, and internal self-verify mandate intact |
| **Combining Command** | `agm orchestrate compact-combine --write-compact-file` / `agm_compact_combine_prompts` (`isWriteCompactFile: true`) / `agm loop plan-run --combine-all --compact-combine` |

#### Conversation Flags, Pinned-First Reuse & `agm instance rp` (`v11.1.0`)
- **`--new` (`isNewChat: true`):** Creates a new chat **only** when explicitly passed or when zero chats exist; always names auto-created or `--new` conversations `<folder-slug>-run` (never literal `"project-run"` or `"-run-run"`).
- **`--pin` / `--unpin` (`isPin` / `isUnpin`):** Strictly idempotent `annotations/<cid>.pbtxt` (`pinned:true`, preserving `title:`, `last_user_view_time:`, `plan_execute:`); mutually exclusive with each other and `--new` + explicit `--conversation <uuid>` errors cleanly.
- **Pinned-First Reuse Ladder (no `--new`):** `Pinned existing root chat -> Active/Latest existing root chat -> Auto-Create <folder-slug>-run (pinned only if --pin)`.
- **`agm instance rp` (`running-prompts`, `agm instances rp`):** Live CLI running/queued prompt snapshot; MCP equivalents: `agm_instance_running_prompts` and `agm_pin_conversation` (`lowerCamelCase` JSON).

### 2.4 Mandatory 800-Step Dual-Phase Architecture, `PLAN_COMPLETE_GATE` & Multi-Repo Rules

#### A. 800-Step Dual-Phase Budget (`P001–P400` HERE + `E001–E400` Target Instance + Origin Verify)
- **Phase 1 — Deep Origin Ultra Planning (`P001..P400`, ceiling `400` steps, 100% HERE in the running Origin/Ultra instance):**
  - Covers Turn-1 Deep Comprehension, `A = 3` read-only `research` subagents, 3-Stage Inbound `/learn` RCA & `strictly-avoid.md` audit, staging **all uploaded screenshots** into `02-spec/21-app/<nn>-<slug>/assets/` (with strictly relative Markdown links), `A = 3` disjoint `self` spec-author subagents, Master Plan (`E001..E_N`), `04-goal-ai-execution-instructions.md` stamped with the V11 Self-Verification Contract (`returnToSenderEnabled: false`), and **Blind-Verifier Gap Analysis (`P350..P400`, target `>= 98%` low-tier readiness)**.
  - **Effort-Proportional Rule (Phase 1):** Use as many planning steps as genuinely needed (up to `400`) — never rush to dispatch before every `file:line` citation, RCA, V11 Self-Verification Contract field, and contract is verified on disk.
- **Phase 2 — Atomic Target Execution & Return (`E001..E400`, ceiling `400` steps, runs in `executorInstanceId`):**
  - Every step `E001..E_N` is **atomic and self-contained**: exact repo-relative file path, verified line range, symbol name, concrete edit, wave ID (`W01..WNN`), `PARALLEL` vs `SEQUENTIAL`, and 1-command verification check so low-tier models (`Gemini Hydrogen Low / Flash`) cannot drift.
  - **Effort-Proportional Rule (Phase 2):** If the task completes cleanly in fewer steps (e.g., `45` or `120` steps), finish in that exact count with **ZERO artificial padding or filler steps**, then transition directly locally to Phase 3 Internal 7-Step Self-Verification (`returnToSenderEnabled: false`). Complex multi-repo work may use up to `400` execution steps.
- **Phase 3 — Executor Internal 7-Step Skeptical Self-Verification & Self-Fix Loop (`loopRound <= maxRounds`):**
  - Independent read-only audit on current `HEAD` in Origin; either closes `GREEN` (`PASS`), dispatches concise `Delta Plan Round N+1` (`CONTINUE`), or escalates `ESCALATED_MAX_ROUNDS` (`FAIL`) at `maxRounds`.

#### B. Hard `PLAN_COMPLETE_GATE` (Anti-Premature-Dispatch Gate — 8 Mandatory Checks)
Live AGM dispatch to `executorInstanceId` is **STRICTLY FORBIDDEN** until ALL 8 checks pass in the running Origin/Ultra instance:
1. Every sentence/clause of the user request maps to an explicit `REQ-01..REQ-NN` entry in `readme.md` and `04-goal-ai-execution-instructions.md`.
2. Every bug/regression has a grounded **4-part RCA** citing real current-`HEAD` file paths and line ranges (zero guessed paths or stale quotes).
3. All user-uploaded screenshots are staged inside `02-spec/21-app/<nn>-<slug>/assets/` with strictly relative links.
4. All relevant spec, cross-link, relative-path, and skill-frontmatter linters exit `0`.
5. **Blind-Verifier Gap Analysis (`P350..P400`)** reports **`0` critical gaps**, zero drifted citations, and unambiguous instructions for low-tier models.
6. **V11 Self-Verification Contract Verified (`returnToSenderEnabled: false`):** `returnToSenderEnabled: false`, `selfVerifyMode: true`, `maxRounds: 3`, `planPath`, `specDir`, `verificationLedgerPath`, `instructionFile`, and `executorInstanceId` are stamped cleanly (NO Return-to-Sender callback).
7. `--dry-run --json` dispatch succeeds and prints the exact verified canonical `repoPath` and target `executorInstanceId`.
8. If the user explicitly asked to review/discuss the task list first OR unresolved product ambiguities remain, **STOP after `--dry-run`** and wait for user approval before executing live dispatch.

#### C. Auditable User-Authorized Stop-and-Replan Protocol
- **Default stays non-cancelling FIFO (`cancel_running_first: false`).**
- When the user explicitly orders stopping a mistaken prior dispatch so Origin can re-plan locally first:
  1. Inspect live target state: `agm orchestrate running --instance <target> --json` and `agm qe status -i <target>`.
  2. Only after explicit user directive, record the audit reason and stop the mistaken queued/running dispatch via AGM (`agm orchestrate stop-running` / explicit Stop action with audit trail). Never cancel silently.
  3. Complete Phase 1 (`P001..P400`) locally here in Origin and pass all 8 checks of `PLAN_COMPLETE_GATE` before re-dispatching.

#### D. Multi-Repo Wave Ordering & SSOT-First Self-Update Rules
- **Multi-Repo Wave Ordering:** When a plan spans multiple repositories (e.g., `bug-reporting-api` -> `Antigravity-Manager` -> `gitmap`), organize waves strictly in dependency order (server/API contract first, client/UI second, shared spec/design-system docs alongside or third), with **separate atomic GitMap commits and pushes per repository**.
- **SSOT-First Self-Update Rule:** Any change to Execute V11 itself (`.md` prompt or `skill.md`) MUST be authored in `gitmap` (Root SSOT) FIRST and mirrored identically to `.agents/skills/`, `.cursor/skills/`, and `01-prompts/14-execute/` across connected repositories.

---

## 3. Unabridged V6 Coding Guidelines, Error Management & Operational Rules (ZERO Reduction)

All rules below are **MANDATORY** in every plan and delta plan authored by Origin AND MUST be embedded verbatim into every dispatched `/goal` AI instruction. Cite rules by ID (`R1`–`R16`).

### 3.0 Target-Repo Stack Overrides (Auto-Load from Repo `agents.md` / `.ai-memory/coding-guidelines.md`)
Always pair the Universal 12-Pillar Matrix below with the target repository's native stack rules so zero cross-language contradictions occur:
- **`Antigravity-Manager` (Rust + TypeScript/React + Tauri):**
  - **Rust (`src-tauri/`):** Return `AppError` / `AppResult` with context; genuinely best-effort ops require BOTH `record_ignored(...)` AND a one-line `// Justification:` comment.
  - **TypeScript (`src/`):** Route failures through `useErrorStore.getState()` (`captureError` for user-facing, `trackWarning` for benign/best-effort — never bare `catch {}`).
  - **Test/Build/Release Gate:** TOTAL BAN on raw `cargo test`, `cargo build`, `npm run build`, `npx tsc --noEmit`, or `--force`. Submit manifests via `agm test enqueue --stdin && agm test`, keep tests in dedicated separate files (`*_tests.rs`, `*.test.ts(x)`), enforce `total_ram_gb > 12.0` free-RAM bypass, and use `agm bump` / `agm deploy` ONLY when version bump or local deployment is explicitly requested.
- **`gitmap` (Go CLI):**
  - `*appfault.AppError` / `Result[T]`, centralized `types.go`, Go `byteenum` (`enum.spec.json` + `03-ai-scripts/82-go-byte-enum-generator.py`), `go test`, and `gitmap swap-binary --from <built-path> --kill --force` for binary swaps.
- **`bug-reporting-api` (PHP / Laravel):**
  - `ServiceResult` + `AppError` + `ErrorCodeType` + `HttpStatusType`, strict DTO validation, zero raw secret logging, and PHPUnit verification.

### 3.1 The 12-Pillar Strict Coding Guidelines Matrix (Auto-Reject on Violation)

1. **Error Management & Full-Thread Leaf Sovereignty (`02-spec/03-error-manage/`):**
   - Zero orphaned or swallowed errors (`_ = err` and empty `catch`/`except` blocks are STRICTLY BANNED).
   - Leaf functions returning `error` or `Result[T]` MUST return `*appfault.AppError` / `*apperror.AppError` or wrapped `error` directly upward. Leaf methods MUST NEVER invoke `cliexit.HandleError` or `os.Exit` and return `nil`.
   - All errors bubble up to top-level command dispatchers (`root.go` / entrypoint) so SQLite audit telemetry (`finishCommandAudit`, `persistLastError`, `errors.db`) captures every failure with failing path and non-sensitive operational variables.
   - Never pass raw integer exit codes (`1`, `2`); ALWAYS use strongly-typed `ExitCodeType` enums (`constants.ExitGeneralError`, `constants.ExitUsageError`) or specialized helpers (`cliexit.HandleGeneralError`, `cliexit.HandleUsageError`, `cliexit.HandleValidationError`).
2. **Monadic Results & Centralized Types (`types.go`):**
   - Fallible functions return `Result[T]` (`result.Wrap[T]`, `result.WrapSlice[T]`, `result.WrapMap[K, V]`) or `*appfault.AppError` / `*apperror.AppError`.
   - Extract domain structs, raw generic instantiations, and Result wrappers into dedicated `types.go` files as single reusable named types (never leak raw generics across signatures).
3. **Parameter Structs (`>2–3` Parameters):**
   - Any function requiring more than 2–3 parameters MUST take a dedicated `*Params` / `*Request` struct instead of long positional lists.
4. **Zero Magic Strings — Constants & Byte Enums (`byteenum`):**
   - Zero raw magic string literals in conditionals, switches, map keys, config lookups, or routes.
   - Group related literals into strongly-typed PascalCase enums ending in `Type` (`ExitCodeType`, `ForgeProviderType`, etc.). For Go byte-backed enums, define `enum.spec.json` and generate via `python 03-ai-scripts/82-go-byte-enum-generator.py` (providing `String()`, `Parse`/`TryParse`, `IsValid()`, `All`/`Values()`).
5. **Function Sizing (`<= 15` Lines Hard Cap):**
   - Functions MUST be `<= 8` lines preferred, `<= 15` lines hard max. Decompose cohesive helpers instead of writing monolithic blocks.
6. **File Sizing (`<= 300` Lines Hard Cap):**
   - Code files (`.go`, `.ts`, `.tsx`, `.rs`, `.py`, `.js`, `.jsx`, `.php`, `.cs`) MUST stay within `150–300` lines (`<= 300` hard max; React UI components `.tsx <= 100` lines). Markdown (`*.md`) and test inventory JSON (`*inventory*.json`, `*catalog*.json`) are exempt. Verify via `gitmap lines --max 300 -r <path>`.
7. **Vertical Spacing & Return Hygiene:**
   - Mandatory blank line before `if`, after closing `}`, before `return`, and around multiline struct literals.
   - Universal UNIX LF (`\n`) line endings and UTF-8 without BOM everywhere (TOTAL BAN on CRLF `\r\n`; rely on `.gitattributes`/`.editorconfig` — do NOT spam `04-newline-fixer.py` after routine edits).
8. **Positive Booleans Only & Zero Nested `if`s:**
   - Every boolean variable, struct field, parameter, and DB column MUST begin with `is` or `has` ONLY (`can`, `should`, `was`, `will`, `did`, `must` are BANNED).
   - TOTAL BAN on negative booleans (`isNot...`, `!isSuccess` — use positive inverted domain names like `isFailed`), explicit `== true` / `== false`, and mixed polarity conditions (`if isA && !isB`).
   - Zero nested `if` blocks — flatten all conditional logic with guard clauses and early returns.
   - Zero in-place object/struct mutation across conditional branches — enforce branch immutability, pure constructor helper returns, and copy-on-write semantics.
9. **Centralized Date-Time Standard (`timeutil`):**
   - NEVER construct ad-hoc timestamp formats (`time.Now().UTC().Format(...)`) inline. Use centralized helpers (`timeutil.NowUTCISO()`, `DateUtil::nowUtcIso()`, `now_utc_iso()`, `nowUtcIso()`).
   - Date display format is ALWAYS `DD-MMM-YY` (e.g., `30-Dec-26`). Code persists UTC+0 everywhere; UI displays machine-local OS timezone; AM/PM is for display only; branch names use DATE only (never time).
10. **Zero Inline Function Calls in `if` Statements:**
    - NEVER write `if err := doWork(a, b, c); err != nil { ... }`. ALWAYS assign on a separate line above the `if`, then evaluate the simple variable:
      ```go
      err := doWork(
          a,
          b,
          c,
      )
      if err != nil {
          return err
      }
      ```
11. **Multiline Parameter & Argument Formatting (`>2` Arguments):**
    - Any function declaration or call site with more than 2 arguments MUST place one argument per line with trailing commas and clean closing-parenthesis alignment.
12. **SQL Repository Pattern, Split-DB & Enum-Driven Dispatch:**
    - Raw SQL (`SELECT ...`, `INSERT ...`, `UPDATE ...`, `DELETE ...`) MUST NEVER appear in CLI handlers, UI layers, or coordinators. Isolate all SQL behind repository interfaces with named SQL constants, PascalCase table names, camelCase columns, and Split-DB layout.
    - Dispatch every domain action via exhaustive enum `switch` statements returning typed errors for unknown values.
    - NEVER swallow `db.Close()` errors (`_ = db.Close()` is BANNED — log or propagate cleanly).

### 3.2 Core Operational Rules (`R1`–`R16` — Inherited Verbatim from V6/V9)
- **R1 Local Build & Test Verification:** Build and test LOCALLY (targeted packages + full touched checks). Do NOT rely on CI/CD; check CI/CD ONLY when BOTH conditions hold: (1) CI/CD is working AND (2) CI/CD is public. Never inject unrequested E2E subtasks into plans.
- **R2 Targeted Checks Only:** Run file/package-scoped linters & tests; a check scanning `0` files is a **FAIL**.
- **R3 Evidence or It Did Not Happen:** Every `DONE`/`PASS` claim MUST cite exact file path, diffstat, or real command output + exit code (`exit 0`).
- **R4 Never Invent Commands, Flags, or Paths:** Verify flags against real CLI help or harmless read-only commands before citing them.
- **R5 Mandatory Subagents (`invoke_subagent`, `A = 3`, `H = 2`, Capacity = 6):** Both Origin (Discovery & Spec Authoring) and the Executor (Implementation Waves) MUST spawn real subagents via `invoke_subagent`; solo execution is an auto-reject failure.
- **R6 One Owner Per File (Disjoint Bounding Boxes):** Zero file overlap between sibling subagents; shared indexes belong exclusively to Lead.
- **R7 Worker Git Ban:** Subagents NEVER run `git` commands (`git add`, `git commit`, `git push`, `git status`, `git diff`, `git checkout`) to prevent `.git/index.lock` crashes.
- **R8 Autonomous Bot Identity (`gitmap-bot <info@rgitmap.com>`):** Executors lock Git identity via `gitmap login set ai-auto antigravity` (NEVER commit under personal human credentials; always pass `--ai-agent <name>`).
- **R9 Atomic GitMap Semantic Commits (No Push = Not Done):** Executor commits ONLY task-owned files in atomic GitMap calls:
  - Feature: `gitmap cpf "<Module> - <summary>"`
  - Fix: `gitmap cbf "<Module> - <summary>"` (or `cpb`)
  - Refactor: `gitmap cfr "<Module> - <summary>"`
  - Chore: `gitmap cpc "<Module> - <summary>"`
  - Release (ONLY when explicitly asked): `gitmap cpr "vX.Y.Z - <summary>"`
  - **BANS:** TOTAL BAN on raw `git commit`, `git add -A`, colons `:`, third brackets `[...]`, conventional prefixes (`feat(...):`), tautological `commit` module, and per-file commits. Never leave work unpushed (`No Push = Not Done`).
- **R10 Zero Unauthorized Releases:** Never bump `version.json`, edit `changelog.md`, or tag releases unless explicitly instructed.
- **R11b Strict Relative Git Paths & Lowercase Hygiene:** Inside all repository `.md`, specs, plans, release notes, and code, use strictly repo-relative paths (`02-spec/...`, `.ai-memory/...`, `cli/...`). TOTAL BAN on Windows drive-letter paths, Unix home-directory absolute paths, or file-URI schemes inside repo files. All doc/spec/skill filenames strictly lowercase (`readme.md`, `skill.md`).
- **R12 No Polling / Immediate Turn Yielding:** Call `invoke_subagent` as the final tool action of the turn and stop calling tools until reactive wakeup.
- **R13 Two-Strike Retry Cap:** If any tool/check fails twice with the same root cause, record exact error output, write a 4-part RCA, and report `BLOCKED` instead of guessing or faking passes.
- **R14 Ambiguity & RCA Routing:** Unresolvable ambiguities go to `.ai-memory/ambiguity/new/<nn>-<slug>-ambiguity.md`; CI/CD/process RCAs go to `.ai-memory/rca/resolved/<nn>-<slug>.md`; application bug RCAs go to `02-spec/22-app-issues/<nn>-<slug>.md`.
- **R15 Zero Generated Artifacts & Safe Binary Swap:** Never commit build outputs, caches, or logs. When replacing a compiled `gitmap` binary locally, ALWAYS use `gitmap swap-binary --from <built-path> --kill --force` (NEVER raw `cp`/`Copy-Item`).
- **R16 Zero Secrets in Standard Repos:** Never log, print, commit, or embed raw passwords, PATs, API keys, JWTs, private keys, or `.env` values. Offload secrets via `gitmap rs` into `repo-secrets` and verify with `python linter-scripts/check-forbidden-strings.py` + `gitmap aum search` regex scan.

### 3.3 Explicit What to Follow vs. What NOT to Follow (Embed in Every `/goal` & Delta Instruction)

| Area | ✅ WHAT TO FOLLOW (Mandatory) | ❌ WHAT NOT TO FOLLOW (TOTAL BAN — Auto-Reject) |
| :--- | :--- | :--- |
| **Origin vs. Executor Role** | Origin plans deeply (optional), dispatches via AGM; Executor implements, runs internal 7-step Phase 3 self-verification locally, archives, pushes & closes | Origin editing application code when dispatching remotely, OR Executor sending verification back to Origin (`returnToSenderEnabled: false`) |
| **V11 Self-Verify Contract (`RCA 902`)** | Resolve canonical repo root (`git rev-parse --show-toplevel`) for initial AGM dispatch; stamp `returnToSenderEnabled: false`, `selfVerifyMode: true`, `maxRounds: 3` | Passing bare `.` on live cross-instance dispatch, or stamping Return-to-Sender requirements in V11 |
| **Executor Internal Self-Verify Final Gate** | After passing local checks, filling `verificationLedgerPath`, and pushing `HEAD`, run Phase 5 (7-Step Deep Self-Verification + read-only `research` verifier, up to `maxRounds = 3`) locally, emit Verdict + 4 Tables, archive & STOP | Reverting/sending verification back to Origin, or rubber-stamping completion without running Phase 5 |
| **Executor Phase 3 Self-Audit & Fix Loop** | Cross-check EVERY `REQ`/step/ledger gate/guideline on `HEAD` inside Executor; emit `GREEN` (`PASS`) only on zero gaps, fix internally up to `maxRounds = 3`, or emit `ESCALATED_MAX_ROUNDS` (`FAIL`) | Skipping Phase 5, faking green ledger rows, emitting raw visible `<<<LOOP_VERDICT_JSON>>>`, or looping past `maxRounds` |
| **Search & File Inspection** | `gitmap aum search "<pat>" <single-dir>`, `gitmap find`, `gitmap lf`, `gitmap cat`, `gitmap log -S`, `gitmap spec next`, `gitmap lines --max 300`, `gitmap mcp serve` | `rg`, `ripgrep`, `grep`, `git grep`, `Select-String`, `findstr`, `Get-ChildItem`, `dir`, `ls`, inline `python -c` file walks or SQLite scripts |
| **Memory & `/learn` Discipline** | Read `.ai-memory/strictly-avoid.md`, `.ai-memory/avoid/`, `.ai-memory/what-to-read.md`, `.ai-memory/rca/`, `02-spec/22-app-issues/`, `agm loop history-intel`; append new rules below `<!-- gitmap-local -->` | Overwriting `.ai-memory/strictly-avoid.md`, ignoring past RCAs, creating rogue `.ai-memory/learned/` clutter, or repeating documented mistakes |
| **Coding Guidelines** | Full 12-Pillar Matrix + Stack Overrides: `*AppError` leaf sovereignty, `Result[T]`, `types.go`, `*Params`, `byteenum`, `<=15L` funcs, `<=300L` files, `is*`/`has*` booleans, zero nested `if`, `timeutil`, SQL repos | Reducing/summarizing coding guidelines, `_ = err`, `os.Exit` in leaves, magic strings, `can`/`should`/`was`/`will` booleans, inline `if err := fn(); err != nil`, raw SQL in handlers |
| **AGM Dispatch Safety** | Auto-resolve canonical repo root + target health + latest chat; `--dry-run` first; non-cancelling FIFO (`cancel_running_first: false`); verify with `agm confirm-running` | Hardcoding wrong/temp repo paths, guessing target instance IDs, auto-cancelling active running prompts, or skipping `agm confirm-running` |
| **Compact / Combine Mode** | Only use compact pointer envelope or `agm orchestrate compact-combine` when user asks for `compact`/combine; keep 100% of coding guidelines, RCA rules & `returnToSenderEnabled: false` intact; require pre-cancel backup if `--cancel-previous` is opted in | Stripping coding guidelines, V11 Self-Verification Contract, or verification gates under the excuse of "compact", or cancelling running prompts silently without backup |
| **Git, Paths & Tests** | Repo-relative paths only in repo files, UNIX LF, hermetic mocked unit tests (never mutate live OS registry/SSH/shell profiles), `gitmap cpf/cbf/cfr/cpc` atomic push, `gitmap swap-binary` | Drive-letter paths or file-URI schemes inside repo files, CRLF, `git commit`, `git add -A`, colons/`:`/brackets `[...]` in commit args, touching unrelated dirty files, unmocked destructive OS tests |

---

## Phase 3 (Origin Dispatch): AGM Auto-Discovery, Dispatch & Live Pickup Verification (Zero Guesswork)

> **Goal of Phase 3:** Automatically discover (1) THIS Origin instance (`originInstanceId`, `originSeqNum`, `originConversationId`) and canonical `originRepoPath` (`git rev-parse --show-toplevel`, NEVER bare `.` on live dispatch per `RCA 902`), (2) the exact healthy target `executorInstanceId`, and (3) the target's latest/active conversation — then dispatch cleanly without cancelling running prompts, PROVE live pickup via `agm confirm-running`, and finish cleanly in Origin (NO Return-to-Sender expected).

### 3.1 Step 1 — Auto-Discover Origin, Canonical Repo Path & Target Instance State (Run First!)

```bash
# 1. Auto-detect THIS Origin planner instance, sequence num, and all peer instances (#1..#N)
agm orchestrate whoami --json

# 2. Resolve canonical repository root (MANDATORY for live dispatch — NEVER pass bare "." per RCA 902!)
#    Use the exact canonical string returned by `git rev-parse --show-toplevel` as <canonicalRepoPath>
git rev-parse --show-toplevel

# 3. Inspect full live system context: instances, screenHealth (login/loading/blank), projects, running prompts, chats
agm mcp context --include-health --json

# 4. Check if a saved loop profile already remembers planner/executor/repo settings
agm loop profile show --repo "<canonicalRepoPath>" --json

# 5. Inspect target executor running/queued prompts and CDP/workspace window readiness (replace <target> e.g. 2-1868 or default-copy-5514)
agm orchestrate running --instance <target> --repo "<canonicalRepoPath>" --json
agm qe status -i <target>
agm qe diagnose -i <target>
```

**MCP Equivalents (Prefer When `agm-loop` MCP Server Is Active):**
- `agm_get_caller_context` (auto-detects current Origin instance, conversation & repo)
- `agm_get_system_context` (`{ "includeHealth": true }`)
- `agm_instances_and_models_list` / `agm_instance_health`
- `agm_resolve_latest_chat` (automatically resolves the latest conversation on the target instance for the canonical repo!)
- `agm_list_chats` / `agm_list_running_prompts`

> [!WARNING]
> **Temp-Path & Workspace-Window Collision Guard (`RCA 902`):**
> Before dispatching, ALWAYS verify that `<canonicalRepoPath>` matches the **real canonical repository root** (`git rev-parse --show-toplevel`) — NEVER pass bare `.` on live cross-instance dispatch and NEVER target an accidental temp clone under an OS temp directory. Check `agm qe diagnose -i <target>`: if `Failure` reports `[workspace_window_unmatched]` or a different project is currently open on `<target>`, NEVER force-inject into the wrong project's active chat! Use `--dispatch-policy fifo` with explicit `--repo "<canonicalRepoPath>"` and report the open-window state clearly to the user.

### 3.2 Step 2 — Validate Spec, Plan & Skills Before Dispatch

Run fast read-only validations in Origin before sending the `/goal` instruction:
```bash
python 03-ai-scripts/53-skill-frontmatter-validator.py
python linter-scripts/check-spec-cross-links.py
python linter-scripts/check-spec-folder-refs.py
python linter-scripts/check-relative-paths.py
```

### 3.3 Step 3 — Dispatch Command Examples (Always `--dry-run` First, Then Live with `<canonicalRepoPath>`!)

Choose the exact AGM dispatch pattern matching the user's request. Every example below uses verified `agm` CLI flags and `lowerCamelCase` MCP JSON.

#### Example A — Default Standard Full `/goal` Dispatch via `agm loop plan-run` (Canonical Repo + Latest Conversation + Non-Cancelling FIFO)
Best when you have saved `02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md` (with stamped V11 Self-Verification Contract, `returnToSenderEnabled: false`) and want AGM to auto-remember the project profile and reuse the target's latest conversation:
```bash
# Preview first (zero DB mutation, zero dispatch):
agm loop plan-run \
  --planner <originInstanceId> \
  --executor <executorInstanceId> \
  --repo "<canonicalRepoPath>" \
  --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md \
  --conv-mode reuse_latest \
  --dispatch-policy fifo \
  --rounds 3 \
  --dry-run --json

# Live dispatch (after dry-run confirms exact canonical repoPath, target instance, and prompt):
agm loop plan-run \
  --planner <originInstanceId> \
  --executor <executorInstanceId> \
  --repo "<canonicalRepoPath>" \
  --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md \
  --conv-mode reuse_latest \
  --dispatch-policy fifo \
  --rounds 3 \
  --json
```
*(One-line subsequent rerun on the same project once the profile is saved:)*
```bash
agm loop rerun --repo "<canonicalRepoPath>" --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md --wait-fifo --json
```

#### Example B — Direct Non-Cancelling FIFO Send via `agm handoff send` or `agm orchestrate send`
Best when sending directly to `<executorInstanceId>` for `<canonicalRepoPath>` (auto-resolving latest conversation when `--conversation` is omitted or `latest`):
```bash
# Option B1: agm handoff send (cleanest file-based A -> B dispatch returning handoffId + Weighted Markdown + JSON)
agm handoff send \
  --from <originInstanceId> \
  --to <executorInstanceId> \
  --repo "<canonicalRepoPath>" \
  --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md \
  --format md --dry-run

agm handoff send \
  --from <originInstanceId> \
  --to <executorInstanceId> \
  --repo "<canonicalRepoPath>" \
  --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md \
  --format md --json

# Option B2: agm orchestrate send (inline prompt text + explicit FIFO policy + tag)
agm orchestrate send \
  --instance <executorInstanceId> \
  --repo "<canonicalRepoPath>" \
  --conversation latest \
  --prompt "<full /goal instruction text with V11 Self-Verification Contract (returnToSenderEnabled: false)>" \
  --dispatch-policy fifo \
  --tag plan_<nn>_v11_r1 \
  --dry-run --json

# Live (remove --dry-run):
agm orchestrate send \
  --instance <executorInstanceId> \
  --repo "<canonicalRepoPath>" \
  --conversation latest \
  --prompt "<full /goal instruction text with V11 Self-Verification Contract (returnToSenderEnabled: false)>" \
  --dispatch-policy fifo \
  --tag plan_<nn>_v11_r1 \
  --json
```
*(MCP Equivalents: `agm_handoff_send` or `agm_send_prompt_to_chat` with `{ "instanceId": "<executorInstanceId>", "repoPath": "<canonicalRepoPath>", "prompt": "<full /goal>", "dispatchPolicy": "fifo" }`.)*

#### Example C — Compact & Triple-Source Combine Examples (When User Asks for `"compact"` or Combining Queued/Running Prompts!)

**C1. Compact `/goal` Pointer Dispatch (User Asked for `"compact"`):**
Keep 100% of the unabridged spec, plan, 12-Pillar Coding Guidelines, `/learn` RCA guardrails, and V11 Self-Verification Contract (`returnToSenderEnabled: false`) on disk in `02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md`, and dispatch a compact `/goal` envelope keeping `returnToSenderEnabled=false` inline (NO Return-to-Sender):
```bash
agm orchestrate send \
  --instance <executorInstanceId> \
  --repo "<canonicalRepoPath>" \
  --conversation latest \
  --dispatch-policy fifo \
  --tag plan_<nn>_v11_compact_r1 \
  --prompt "/goal [V11 Round 1/3] Execute Plan <NN> (<slug>) Waves W01-WNN to 100% PASS on gates V01-VNN. V11 Self-Verification: returnToSenderEnabled=false, selfVerifyMode=true, planPath=.ai-memory/plans/pending/<nn>-<slug>.md, specDir=02-spec/21-app/<nn>-<slug>, verificationLedgerPath=.ai-memory/plans/subtasks/<nn>-<slug>/02-verification.md, instructionFile=02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md, loopRound=1, maxRounds=3. Read and follow EVERY rule verbatim from 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md. /learn MUST-OBEY: read .ai-memory/strictly-avoid.md + past RCAs cited in spec. Non-negotiable: full 12-Pillar V6 Coding Guidelines + Stack Overrides, A=3 subagents, hermetic tests, local verification, atomic gitmap push, AND NO Return-to-Sender — run internal 7-step self-verification locally (maxRounds=3), archive plan, commit & push, and STOP." \
  --dry-run --json
```

**C2. AGM Compact Triple-Source Combine (`agm orchestrate compact-combine` — Fuzzy Project + Running-First Conversation + Deduplicated Merge of Running + Queued + New Goal):**
```bash
# Preview compact combine (auto-resolves canonical project & active running conversation; zero mutation):
agm orchestrate compact-combine \
  --instance <executorInstanceId> \
  --project "<canonicalRepoPath>" \
  --prompt "/goal [V11 Round 1/3] Execute Plan <NN> (<slug>) following 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md — preserve all 12-Pillar V6 Coding Guidelines, /learn RCA guardrails, returnToSenderEnabled=false, and internal 7-step self-verification (NO Return-to-Sender)." \
  --dispatch-policy merge-keep \
  --dry-run --json

# Live non-cancelling compact combine (merge-keep preserves active turn safely):
agm orchestrate compact-combine \
  --instance <executorInstanceId> \
  --project "<canonicalRepoPath>" \
  --prompt "/goal [V11 Round 1/3] Execute Plan <NN> (<slug>) following 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md — preserve all 12-Pillar V6 Coding Guidelines, /learn RCA guardrails, returnToSenderEnabled=false, and internal 7-step self-verification (NO Return-to-Sender)." \
  --dispatch-policy merge-keep \
  --json
```

**C3. Compact Combine with `agm loop plan-run` or `agm orchestrate merge-rerun`:**
```bash
# Loop plan-run with compact triple-source combine:
agm loop plan-run \
  --planner <originInstanceId> \
  --executor <executorInstanceId> \
  --project "<canonicalRepoPath>" \
  --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md \
  --combine-all --compact-combine \
  --dispatch-policy merge-keep \
  --dry-run --json

# Merge last 2 or 3 prompts safely (non-cancelling default):
agm orchestrate merge-rerun \
  --instance <executorInstanceId> \
  --repo "<canonicalRepoPath>" \
  --conversation latest \
  --merge-last 3 \
  --dispatch-policy merge-keep \
  --file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md \
  --dry-run --json

# ONLY if user EXPLICITLY asks to cancel & replace superseded prompts (creates mandatory pre-cancel backup snapshot first):
agm orchestrate compact-combine \
  --instance <executorInstanceId> \
  --project "<canonicalRepoPath>" \
  --prompt "<compact /goal with V11 returnToSenderEnabled=false>" \
  --cancel-previous \
  --dispatch-policy merge-cancel-rerun \
  --dry-run --json
```

**C4. MCP Compact Combine (`agm_compact_combine_prompts` — `lowerCamelCase` JSON):**
```json
{
  "instanceId": "<executorInstanceId>",
  "project": "<canonicalRepoPath>",
  "prompt": "/goal [V11 Round 1/3] Execute Plan <NN> following 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md and self-verify locally with NO Return-to-Sender",
  "dispatchPolicy": "merge-keep",
  "cancelPrevious": false,
  "isDryRun": true
}
```

#### Example D — Optional Pre-Dispatch Plan Loop Quality Gate (`>=98%` 6-Dimension Readiness Rubric)
Use when hardening a complex plan for low-tier executors before dispatch:
```bash
# 1. Start bounded 2-round Plan Loop (6-dimension 100pt rubric, target >=98%)
agm loop plan-loop start \
  --planner <originInstanceId> \
  --executor <executorInstanceId> \
  --repo "<canonicalRepoPath>" \
  --goal "<concise goal>" \
  --plan-loops 2 \
  --min-confidence 98 \
  --plan-file .ai-memory/plans/pending/<nn>-<slug>.md \
  --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md \
  --json

# 2. Record audit round & auto-dispatch non-cancelling FIFO once >=98%
agm loop plan-loop audit <PL-XXXX> --round 1 --score 99 --fixes "Grounded all citations, /learn RCA guards, V11 Self-Verification Contract (returnToSenderEnabled=false), and V01-VNN gates" --auto-dispatch --json

# 3. Or dispatch explicitly after review:
agm loop plan-loop dispatch <PL-XXXX> --executor <executorInstanceId> --dry-run --json
```

#### Example E — Silent-Daemon PEV Companion Mode (One-Way Dispatch, NO Return-to-Sender)
```bash
# V11 does NOT use `agm handoff roundtrip` (no Return-to-Sender back to Origin).
# Run one-way dispatch or self-contained executor-side PEV with zero cross-instance bounce-back:
agm pev run \
  --executor <executorInstanceId> \
  --repo "<canonicalRepoPath>" \
  --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md \
  --plan-enabled --execute-enabled --verify-enabled \
  --wait-owner executor --wait-mode silent --json
```

### 3.4 Step 4 — Mandatory Post-Dispatch Live Confirmation Gate (`agm confirm-running`)

NEVER stop after `send` without verifying whether the target instance genuinely received/queued the prompt across all 4 sources (PID/CDP, `repo_prompts.db`, CDP `/json/list`, and `transcript_full.jsonl`/`.db-wal`):

```bash
# 4-source live run verification (exits 0 on RunningConfirmed / Completed / QueuedPending with --allow-queued)
agm confirm-running \
  02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md \
  <executorInstanceId> \
  -p "<canonicalRepoPath>" \
  --wait-secs 30 \
  --allow-queued \
  --json

# Inspect queue state & exact promptId confirmation:
agm qe status -i <executorInstanceId>
agm qe inspect <promptId> --json
```
*(MCP equivalent: `agm_confirm_running` with `{ "goal": "02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md", "instance": "<executorInstanceId>", "projectPath": "<canonicalRepoPath>", "waitSecs": 30, "isAllowQueued": true }`.)*

- **If `state == "RunningConfirmed"` or `"Completed"`:** Dispatch succeeded live — **STOP IMMEDIATELY IN ORIGIN** and emit the Phase 6 Handoff Report (NO Return-to-Sender expected — Executor self-verifies locally).
- **If `state == "QueuedPending"` with `[workspace_window_unmatched]`:** Report the exact `promptId`, the open window mismatch on `<executorInstanceId>`, and the 1-line recovery command (`agm qe retry <promptId> --json` once `<executorInstanceId>` opens the canonical repo window). NEVER silently force-inject into the wrong project's chat!
- **If `state == "InstanceOffline"` or `"Stalled"`:** Check `agm instances health-check <executorInstanceId> --json` and report the exact blocker honestly.

---

## Phase 4 (Executor Side): Mandatory Local Transition to Phase 3 Self-Verification (NO Return-to-Sender)

> **CRITICAL V11 EXECUTOR INVARIANT:** Execution in `executorInstanceId` is **NOT COMPLETE** when code edits and initial local checks finish — AND you MUST **NOT** send verification back to Origin (`returnToSenderEnabled: false`). After pushing `HEAD`, transition **DIRECTLY AND LOCALLY** into **Phase 5 (Executor Internal 7-Step Skeptical Self-Verification)** inside the **SAME execution instance**.

### 4.1 Executor Pre-Self-Verify Completion Checklist
1. Finish all waves `W01..WNN` (or internal self-fix round steps) under 100% of the 12-Pillar V6 Coding Guidelines, Stack Overrides, and embedded `/learn` guardrails.
2. Execute all required local verification gates `V01..VNN` (`R1`, `R2`, `R3`) and write **verbatim command outputs, exit codes, `<headSha>`, exact touched file list (`git diff --name-only`), `gitmap lines --max 300` file-size results, and coding-guideline self-check** (simplified `if/else`, zero nested `if`s, `<=15L` functions, `<=300L` files / `.tsx <=100L`, positive `is*`/`has*` booleans, zero swallowed errors) into `verificationLedgerPath` (ZERO `NOT DONE` or fake-green rows).
3. **If UI-based:** record the exact local preview/dev URL, captured Playwright screenshot paths (`1440x900` desktop + `390x844` mobile, dark + light where supported), console/network error check, and any known visual caveats inside `verificationLedgerPath`.
4. **If executing internal self-fix Round `>= 2`:** explicitly list every prior `GAP-xx`, `CG-GAP-xx`, and `UI-GAP-xx` ID and state whether it is now `RESOLVED` (with exact `file:line` & proof) or `REMAINING` (with blocker).
5. Persist any newly discovered bugs or process traps as 4-part RCAs (`.ai-memory/rca/resolved/` or `02-spec/22-app-issues/`) and append durable anti-patterns below `<!-- gitmap-local -->` in `.ai-memory/strictly-avoid.md`.
6. Commit & push ONLY task-owned files immediately once written via atomic GitMap semantic verbs (`gitmap cpf`/`cbf`/`cfr`/`cpc` — `"No Push = Not Done"`), then record `<headSha>` (`git rev-parse HEAD`). **Immediate Commit-When-Written Mandate (Multi-Agent / Multi-Instance):** Code does NOT have to be perfect to commit, and NEVER wait for blocked/deferred tests or other agents'/instances' dirty or pre-staged WIP to clear; stage strictly explicit task-owned paths and mark any unverified/env-blocked tests honestly as `NOT DONE` / `IN_PROGRESS`.

### 4.2 Direct Local Transition to Phase 5 (NO Cross-Instance Bounce-Back)
- **DO NOT** invoke any return-to-sender handoff back to Origin (`returnToSenderEnabled: false`).
- **DO NOT** message Origin to request review or verification.
- Immediately proceed inside this **SAME executor instance** to **Phase 5: Executor Internal 7-Step Skeptical Self-Verification & Internal Self-Fix Loop (`maxRounds = 3`)**.

## Phase 5 (Executor Internal — Phase 3 Skeptical Self-Auditor): 7-Step Deep Self-Verification & Internal Self-Fix Loop (`maxRounds = 3`)

> **Trigger:** Immediately after Phase 4 completes inside the **SAME executor instance** (`returnToSenderEnabled: false`, **ZERO Return-to-Sender**).
> **Auditor Stance:** **SKEPTICAL INDEPENDENT SELF-AUDITOR.** Spawn a read-only `research` verifier subagent (`invoke_subagent`) to audit current `HEAD` on disk against `planPath`, `specDir`, `instructionFile`, and `verificationLedgerPath`. Treat every prior summary claim as an unverified hypothesis until proven directly from disk!

### 5.1 Mandatory 7-Step Skeptical Self-Verification Checklist (`V11.0`)

1. **Step 1 — Sync `HEAD` & Inspect Real Git Telemetry:**
   - Run `gitmap pull` to pull the executor's latest pushed commits.
   - Inspect `git log -n 10 --stat`, `git diff <base-sha>..HEAD --stat`, and `git status --porcelain`.
   - Verify `<headSha>` is pushed on the remote branch, zero unrelated/pre-existing dirty files were corrupted, and zero secrets or stray build artifacts were committed.
2. **Step 2 — Actual-Code vs. Task-Intent & Assumption Audit:**
   - Re-read the **SAME Plan** (`planPath`), **SAME Spec** (`specDir`), and **SAME Goal** (`instructionFile`).
   - Using GitMap (`gitmap cat`, `gitmap aum search`), read the **actual implemented code on disk** — NEVER trust executor self-reports alone!
   - Explicitly challenge every task assumption: Does the real code actually solve what the task needed end-to-end? Verify wiring, edge cases, error paths, CLI/API/MCP contracts, and state transitions. Flag any missing requirement, partial stub, TODO/FIXME placeholder, dead wire-up, missing UI/CLI/MCP parity, or undocumented deviation as `GAP-xx`.
3. **Step 3 — Mandatory Playwright Live UI Visual Inspection & Notes *(Required for ALL UI-Based Tasks)*:**
   - **Trigger:** Any change touching frontend/UI files (`.tsx`, `.jsx`, `.vue`, `.svelte`, `.css`, `.html`, embedded web UI, desktop/Tauri/WebView UI, modals, menus, cards, notifications, or slides).
   - **Mandatory Procedure (Read-Only Against Running/Built App):**
     1. Start or connect to the local app, preview, or embedded UI server cleanly (do not leave zombie processes behind).
     2. Open **every** changed/affected UI route, modal, dropdown, and state using **Playwright**, capturing screenshots at desktop (`1440x900`) AND narrow/mobile (`390x844`), across dark and light modes where supported. Assert zero console errors, zero failed network requests, zero horizontal overflow (`scrollWidth <= clientWidth`), and zero clipped/overlapping interactive rects.
     3. **Visually inspect EVERY captured `.png` screenshot directly via `read_file`** (TOTAL BAN on claiming UI passes without viewing the actual rendered images!).
     4. Write an explicit **`### UI/UX Visual Verification Notes (Playwright)`** section in the audit report documenting: routes/viewports opened, screenshot paths inspected, observed layout/alignment/contrast/spacing/hover/truncation issues, and concrete UI/UX improvements needed (checked against `02-spec/07-design-system/` `00-`, `47-`, `53-`, `69-`, `80-`..`83-`, `D-THEME-31`).
     5. If ANY visual defect or actionable UI/UX improvement is observed, record it as `UI-GAP-xx`, **DO NOT emit `GREEN`**, fix it directly inside the SAME executor instance during internal self-fix Round `N+1` (up to `maxRounds = 3`), and re-verify!
4. **Step 4 — Mandatory Coding-Guideline Verification & Scorecard Audit *(Exact `file:line` Inspection)*:**
   - Run `gitmap lines --max 300 -r <touched-files>` (plus `.tsx <= 100L` check) and targeted guideline linters (`05-guideline-autofixer.py --check-only`, `check-design-system.py` for UI, `check-relative-paths.py`, `check-forbidden-strings.py`), **AND** directly inspect touched code files for every rule below:
     - **File Line Caps:** `<= 300L` hard max (`<= 100L` for React `.tsx` components) — report exact line count for every violator.
     - **Function Line Caps:** `<= 8L` preferred, `<= 15L` hard max — report exact `file:line` for every oversized function.
     - **Simplified `if/else` & Zero Nested `if`s:** Zero nested `if` blocks; flatten conditionals with guard clauses / early returns; replace repetitive `if/else` ladders with map dispatch or exhaustive enum switches.
     - **Positive Booleans Only (`is*`/`has*`):** Zero `can`/`should`/`was`/`will`/`did`/`must`, zero `isNot*`, zero `!isSuccess`, zero `== true`/`== false`, zero mixed-polarity conditions.
     - **Error Sovereignty & Zero Swallowed Errors:** Typed `*AppError`/`Result[T]`, zero `_ = err` or empty `catch`, zero leaf `os.Exit`/`cliexit.HandleError`, zero raw exit integers.
     - **Constants / `byteenum`, Parameter Structs (`>2-3` args), Multiline Formatting, SQL Repository Isolation, Centralized `timeutil`, Branch Immutability, UNIX LF, Repo-Relative Paths & Zero Secrets.**
   - Emit a mandatory **`### Coding Guideline Compliance Audit`** table in every Phase 3 Verdict Card listing `PASS`/`FAIL`, compliance score (e.g., `8/10`), and exact `file:line` violations (`CG-GAP-xx`).
5. **Step 5 — Audit `verificationLedgerPath` & Re-Verify Thin Claims:**
   - Read `verificationLedgerPath` verbatim. Confirm ZERO `NOT DONE`, skipped, mocked-out-subject, weakened-assertion, or fake-green rows.
   - If any gate output looks thin, stale, or inconsistent with `HEAD`, re-run targeted read-only verification checks/linters independently on `HEAD`.
6. **Step 6 — Cumulative-Context Internal Self-Fix Round (`N+1` up to `maxRounds = 3` — ZERO Cross-Instance Bounce-Back):**
   - When ANY `GAP-xx`, `CG-GAP-xx`, or `UI-GAP-xx` exists AND `loopRound < maxRounds` (default `3`, running `2-3+` rounds as needed until `GREEN`), fix all defects **internally inside the SAME executor instance** with cumulative round tracking — **ZERO cross-instance bounce-back and ZERO return message to Origin**.
   - **Mandatory Cumulative Context Escalation (Every Internal Round Adds More Tracking Context):**
     1. **Cumulative Round Ledger (`Round 1..N`):** Prior commit SHAs, what is now `PASS` (do not regress!), and what remains `FAIL` or newly regressed.
     2. **Exact Code-Assumption & Functional Gaps (`GAP-xx`):** `file:line`, expected behavior vs actual code on `HEAD`, concrete before/after patch spec.
     3. **Exact Coding-Guideline Remediation List (`CG-GAP-xx`):** Every file `>300L` (`.tsx >100L`), function `>15L`, nested `if` / unsimplified `if/else`, invalid boolean, swallowed error, or magic string with exact refactor target (extract helper name, invert guard clause, split file).
     4. **Exact Playwright Visual Observation Notes & UI/UX Improvement Plan (`UI-GAP-xx`, when UI task):** Screenshot path, exact visual/UX defect observed, design-system token/rule violated, and concrete component/CSS fix.
     5. **Re-Verify Locally (`loopRound = N+1`):** Re-run affected verification gates + idempotency checks, commit & push cleanly via GitMap, and re-run Phase 5 Steps 1–5 internally.
7. **Step 7 — Final Verdict, 4 Completion Tables, Archive & Clean Stop (`GREEN` vs. `INTERNAL_SELF_FIX_LOOP` vs. `ESCALATED_MAX_ROUNDS`):**

#### Outcome A — `GREEN` (`PASS`, Zero Gaps, Zero Guideline Violations, Zero UI Defects)
1. Emit a clean **Weighted Markdown Verdict Card** starting with `## Audit Verdict — PASS` (NEVER dump visible raw `<<<LOOP_VERDICT_JSON>>>` blocks!):
   ```markdown
   ## Audit Verdict — PASS

   **GREEN — All requirements, code assumptions, coding guidelines, and Playwright UI checks verified; nothing missing; loop closed.**

   | Version / Round | Commit | Verification Gates | REQs Verified | Guideline Score | UI Check | Known Gaps |
   | :--- | :--- | :--- | :---: | :---: | :---: | :---: |
   | V11 Round `<loopRound>/<maxRounds>` | `<shortSha>` | `V01–VNN PASS` | `NN / NN` | `10/10` | `PASS` / `N/A` | `0` |

   ### Executive Summary
   - Independently verified actual code on `<headSha>` against `<planPath>`, `<specDir>`, and `<verificationLedgerPath>`. Zero missing requirements, zero 12-Pillar violations, zero `/learn` RCA regressions, and verified Playwright UI screenshots (when applicable).

   ### Coding Guideline Compliance Audit
   | Check | Status | Score | Evidence / `file:line` |
   | :--- | :---: | :---: | :--- |
   | File line caps (`<=300L`, `.tsx <=100L`) | `PASS` | `PASS` | `gitmap lines --max 300` clean |
   | Function line caps (`<=15L`, `<=8L` pref) | `PASS` | `PASS` | Checked across touched files |
   | Zero nested `if`s & simplified `if/else` | `PASS` | `PASS` | Flattened guards / map or enum switch |
   | Positive booleans (`is*`/`has*` only) | `PASS` | `PASS` | Zero `can`/`should`/`was`/`will`/`isNot*` |
   | Error sovereignty & zero swallowed errors | `PASS` | `PASS` | Typed `*AppError`/`Result[T]` |
   | Constants/`byteenum`, SQL repo, LF, paths, secrets | `PASS` | `PASS` | Linters exit `0` |

   ### UI/UX Visual Verification Notes (Playwright)
   - Routes/viewports opened, screenshot `.png` paths inspected via `read_file`, zero visual/overflow/contrast defects observed (or `N/A — non-UI task`).

   ### Verification & Test Gates
   - [Concise bullet proof citing real verified commands & exit 0 results.]

   ### Known Gaps & Caveats
   - None (`0` gaps).

   <!-- agm:loop-verdict-json {"status":"PASS","decision":"GREEN","loopRound":<loopRound>,"maxRounds":<maxRounds>,"commitSha":"<headSha>","missingCount":0,"gapCount":0,"cgGapCount":0,"uiGapCount":0,"returnToSenderEnabled":false,"selfVerifyMode":true} -->
   ```
2. Render all 4 Completion Tables (`Task Matrix`, `Coding Guidelines`, `File Ownership`, `Git Delivery`) in `verificationLedgerPath` and your final response.
3. Archive the master plan from `.ai-memory/plans/pending/<nn>-<slug>.md` to `.ai-memory/plans/completed/<nn>-<slug>.md` (and mark completed in `02-spec/21-app/readme.md` if maintained).
4. Commit & push cleanly via scoped GitMap verbs (`No Push = Not Done`).
5. **STOP cleanly inside Executor — ZERO Return-to-Sender message sent to Origin.**

#### Outcome B — `INTERNAL_SELF_FIX_LOOP` (`CONTINUE`, Functional / Guideline / UI Gaps Found AND `loopRound < maxRounds`)
1. Record every `GAP-xx`, `CG-GAP-xx`, and `UI-GAP-xx` defect with exact `file:line`, guideline rule, or Playwright observation inside the cumulative round ledger (if a true product ambiguity requires user input, persist it to `.ai-memory/ambiguity/new/` and pause instead of guessing).
2. Fix all verified defects **directly inside this SAME executor instance** (Round `N+1`, up to `maxRounds = 3`) — **ZERO cross-instance dispatch and ZERO return message to Origin**.
3. Re-run all affected verification gates + linters + idempotency checks, update `verificationLedgerPath`, commit & push cleanly, and repeat Phase 5 Steps 1–5 internally.

#### Outcome C — `ESCALATED_MAX_ROUNDS` (`FAIL`, Remaining Gaps AND `loopRound >= maxRounds`)
1. **Hard Anti-Infinite-Loop Stop:** NEVER start internal Round `maxRounds + 1`!
2. Emit Weighted Markdown `## Audit Verdict — FAIL` card with the 4 Completion Tables:
   ```markdown
   ## Audit Verdict — FAIL

   **ESCALATED_MAX_ROUNDS — Hard cap (`<maxRounds>` internal self-fix rounds) reached with `<K>` unresolved gap(s); human review required.**

   > **Caveats (`<K>`):** Internal self-fix loop stopped cleanly at `maxRounds`. Exact unresolved defects on `<shortSha>` are listed below for human decision.

   ### Unresolved Gaps After Round `<loopRound>/<maxRounds>`
   - `GAP-01`: `<rel-path>:<line>` — `<exact remaining defect and why prior round did not resolve it>`

   <!-- agm:loop-verdict-json {"status":"FAIL","decision":"ESCALATED_MAX_ROUNDS","loopRound":<loopRound>,"maxRounds":<maxRounds>,"commitSha":"<headSha>","gapCount":<K>,"returnToSenderEnabled":false,"selfVerifyMode":true} -->
   ```
3. **STOP cleanly for human intervention — ZERO Return-to-Sender message sent to Origin.**

---

## Phase 6: Origin Handoff Report & Immediate Stop (NO Return-to-Sender)

Once the spec packet, master plan, subtasks, `/goal` instruction with V11 Self-Verification Contract (`returnToSenderEnabled: false`), validations, AGM dispatch, and `agm confirm-running` check are complete, **STOP IMMEDIATELY IN ORIGIN** (do NOT poll in a loop and do NOT start coding in Origin — NO Return-to-Sender expected) and output:

```markdown
### ✅ Origin V11 Plan-Dispatch & Self-Verify Handoff Summary

| Field | Value |
| :--- | :--- |
| **Origin Planner Instance (Optional Phase 1)** | `<originInstanceId>` (`<originSeqNum>`, chat `<originConversationId>`) — Planning & Dispatch ONLY (NO Verification Return) |
| **Target Executor Instance** | `<executorInstanceId>` |
| **Loop Round / Cap** | `Round <loopRound> / <maxRounds>` |
| **Dispatch Mode** | `<Full /goal FIFO | Compact /goal | Compact-Combine | Plan-Loop>` |
| **Prompt / Run / Handoff ID** | `<promptId / runId / handoffId>` |
| **`agm confirm-running` State** | `<RunningConfirmed | QueuedPending | Completed | Blocker>` (`exit <code>`) |
| **Self-Verification Contract** | `returnToSenderEnabled: false`, `selfVerifyMode: true`, `maxRounds: 3` — Executor self-verifies locally & closes |

### 📚 `/learn` Past RCAs & `strictly-avoid.md` Guardrails Embedded
- `<source file / RCA-ID>`: `<1-sentence historical trap -> concrete rule embedded in /goal>`

### 📁 Authored Spec, Plan & `/goal` Artifacts
- Spec Hub: `02-spec/21-app/<nn>-<slug>/readme.md`
- Architecture & `/learn` Spec: `02-spec/21-app/<nn>-<slug>/01-architecture-and-rca-learn-spec.md`
- Contracts & Data Spec: `02-spec/21-app/<nn>-<slug>/02-component-contracts-and-data-spec.md`
- Verification Spec (`V01`–`VNN`): `02-spec/21-app/<nn>-<slug>/03-verification-and-testing-spec.md`
- Self-Contained Closed-Loop `/goal` Instruction: `02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md`
- Master Plan (`E001..E_N`): `.ai-memory/plans/pending/<nn>-<slug>.md`
- Subtasks & Ledger: `.ai-memory/plans/subtasks/<nn>-<slug>/00-start-here.md`, `01-waves-execution-guide.md`, `02-verification.md`

### ✅ Validation & Safety Confirmation
- `53-skill-frontmatter-validator.py` -> `exit 0` (when skills touched)
- `check-spec-cross-links.py` / `check-spec-folder-refs.py` / `check-relative-paths.py` -> `exit 0`
- Confirmed: zero application source files modified in Origin; zero pre-existing uncommitted files touched; zero active prompts cancelled; canonical `originRepoPath` verified (`RCA 902`).

### ❓ Open Ambiguities (If Any)
- None (or exact link to `.ai-memory/ambiguity/new/<nn>-<slug>-ambiguity.md` with safe defaults applied).
```

---

## 4. Targeted Linter & Verification Scripts Reference (R2)

- **Skill Frontmatter Validator:** `python 03-ai-scripts/53-skill-frontmatter-validator.py`
- **Coding Guidelines & Boolean Linter:** `python 03-ai-scripts/05-guideline-autofixer.py <folder> --check-only --ext <.ext>`
- **Spec Cross-Link Linter:** `python linter-scripts/check-spec-cross-links.py`
- **Spec Folder Reference Linter:** `python linter-scripts/check-spec-folder-refs.py`
- **Relative Path Linter:** `python linter-scripts/check-relative-paths.py`
- **Forbidden Strings / Secrets Linter:** `python linter-scripts/check-forbidden-strings.py`
- **File Line-Cap Check:** `gitmap lines --max 300 -r <path>`
- **Fleet Prompt & Skill Sync (From `gitmap` Root SSOT):**
  - Dry-run: `gitmap cg sync --all --dry-run` (or `python 03-ai-scripts/76-sync-shared-from-gitmap.py --fleet --dry-run`)
  - Live sync: `gitmap cg sync --all --yes` (or `python 03-ai-scripts/76-sync-shared-from-gitmap.py --fleet`)

---

## 5. Final Non-Negotiable Self-Audit (Origin Dispatch & Executor Internal Self-Verify Gates)

- [ ] **Top-Instruction Priority Honored:** Every directive, target instance, `maxRounds` override, compact flag, and constraint above this prompt was obeyed verbatim.
- [ ] **800-Step Dual-Phase & 8-Check `PLAN_COMPLETE_GATE` Passed:** Phase 1 (`P001–P400`, effort-proportional) completed 100% locally in Origin; Phase 2 (`E001–E400`, effort-proportional, zero filler) is atomic for low-tier models; all 8 `PLAN_COMPLETE_GATE` checks (mapping, 4-part RCAs, staged `assets/`, linters, Gap Analysis `P350–P400`, stamped V11 Self-Verification Contract `returnToSenderEnabled: false`, `--dry-run`, user-approval hold if requested) passed BEFORE any live dispatch.
- [ ] **V11 Self-Verification Contract Stamped (`returnToSenderEnabled: false`, `RCA 902`):** `returnToSenderEnabled: false`, `selfVerifyMode: true`, `maxRounds: 3`, `planPath`, `specDir`, `verificationLedgerPath`, `instructionFile`, and `executorInstanceId` are stamped verbatim in the `/goal` instruction (canonical `--repo` passed on live Origin->Executor dispatch, NEVER bare `.`; NO Return-to-Sender).
- [ ] **Zero App Code Executed in Origin:** Origin authored specs, plans, subtasks, and `/goal` instructions ONLY (Phase 3 verification executes internally inside the Executor with NO Return-to-Sender) — zero edits to application source code, zero unrelated dirty files touched.
- [ ] **3-Stage `/learn` Loop Executed:** Read `.ai-memory/strictly-avoid.md`, `.ai-memory/avoid/`, past RCAs (`.ai-memory/rca/`, `02-spec/22-app-issues/`), and `agm loop history-intel`; embedded concrete never-repeat guardrails and outbound `/learn` persistence rules into every dispatched instruction.
- [ ] **Zero Coding Guideline Reduction (Stack-Adaptive):** All 12 Pillars of V6 Coding Guidelines + target-repo Stack Overrides (`Antigravity-Manager` Rust/TS `agm test`/`agm bump`/`agm deploy`, `gitmap` Go, `bug-reporting-api` PHP), `R1`–`R16`, and explicit `What to Follow / What NOT to Follow` checklists are intact in every dispatched instruction.
- [ ] **Mandatory Subagents Used (`A = 3`):** Discovery (`research`) and disjoint Spec/Plan authoring (`self`) used real `invoke_subagent` calls with zero file overlap and zero worker git commands.
- [ ] **V11 In-Executor Self-Verification Enforced (`returnToSenderEnabled: false`):** Phase 5 runs locally inside the same executor instance (`returnToSenderEnabled: false`, ZERO Return-to-Sender back to Origin)!
- [ ] **Executor Phase 3 Internal 7-Step Self-Verification & Bounded Self-Fix Loop Enforced (`v11.0.0`):** Inside the same Executor on `HEAD`, reads actual code against task assumptions (`GAP-xx`), opens UI-based tasks in Playwright to inspect rendered `.png` screenshots via `read_file` and writes `UI/UX Visual Verification Notes` (`UI-GAP-xx`), emits the `Coding Guideline Compliance Audit` table (`<=300L` files / `.tsx <=100L`, `<=15L` funcs, zero nested `if`s, simplified `if/else`, positive `is*`/`has*` booleans, error sovereignty — `CG-GAP-xx`), executes cumulative-context internal self-fix rounds inside the **same executor instance** across 2–3+ rounds (`loopRound < maxRounds`), emits Weighted Markdown `## Audit Verdict — PASS|CONTINUE|FAIL` + hidden `<!-- agm:loop-verdict-json ... -->`, archives on `GREEN`, and escalates `ESCALATED_MAX_ROUNDS` cleanly at `maxRounds`.
- [ ] **SSOT-First, AGM Safety & Path/LF/Secret Hygiene Verified:** V11 edited in `gitmap` Root SSOT first; `--dry-run` + non-cancelling FIFO + `agm confirm-running` verified; strictly repo-relative paths in repo files (zero drive letters or file-URI schemes), pure UNIX LF (`\n`), lowercase filenames, and zero secrets anywhere.

---

## 6. V11.0 Precision, Strict `RCA` 4+1, Folder Separation & Design Glow Rules (`Spec 593`)

### 6.1 Mandatory Turn-1 Task List (`PLAN_COMPLETE_GATE #1`)
- Before editing any source file, emit a numbered `Task-01..Task-NN` table mapping **1:1** to every prompt requirement, acceptance criterion, owner wave, target path, and verification command.
- Enforce `PLAN_COMPLETE_GATE #1`: fail and stop if any user requirement lacks a `Task-XX` row, owner wave, target path, or verification command. Keep `Task-01..Task-NN` pinned in the plan ledger until every row reaches `PASS` with concrete tool output.

### 6.2 Low-Tier Gemini Hydrogen Low/Medium Precision Contract
Every micro-batch (`<= 5-8` files per wave) handed to a worker or low-tier model MUST specify all 6 fields before editing:
1. **Exact repo-relative path** and verified `file:line` range (zero guessed paths).
2. **Exact symbol / selector / route / table name** to modify.
3. **Concrete Before/After patch spec** (minimal surgical diff, zero vague prose).
4. **Static cap check** (function/file line limit, zero nested `if`, UNIX LF, positive `is*`/`has*` booleans).
5. **1-line verification command** (compile, lint, test, or CI script).
6. **Bounded micro-batch size** (`<= 5-8` files; split larger work across sequential waves).

### 6.3 Strict `RCA` 4+1 Structure & Inbound Learning Gate
Always spell the acronym **`RCA`** (Root Cause Analysis) accurately across all prompts, skills, memory files, and commit messages. Every bug, regression, or failed gate MUST record the **4+1 structure**:
- **(1) What:** Exact symptom, failing command/UI state, and affected repo/file/line.
- **(2) Why:** Verified underlying root cause (backed by read evidence, zero guessing).
- **(3) How:** Mechanism by which the defect manifested at runtime, build, or visual render.
- **(4) Solution:** Surgical code/config/spec change plus verification proof.
- **+ (5) What to learn:** Reusable prevention rule appended below `<!-- gitmap-local -->` in `.ai-memory/strictly-avoid.md` (with detailed records stored in `.ai-memory/rca/` or `02-spec/22-app-issues/`).

### 6.4 Folder Separation Rule
- **Simple Concise Index:** `.ai-memory/plans/pending/<nn>-<slug>.md` (`<= 90L` checklist, wave mapping, status, and links only).
- **Deep Exhaustive Spec:** `02-spec/21-app/<nn>-<slug>/` (modular `readme.md` + numbered sub-specs `<= 195L` each) with atomic wave steps in `.ai-memory/plans/subtasks/<nn>-<slug>/` and gate table `02-verification.md` (`NOT DONE` until real evidence pasted).

### 6.5 UI/UX Design-System References, Memory Preservation & Verification Gates
- Load only matching contracts from `02-spec/07-design-system/`: `00-universal-ai-contract.md`, `47-css3-03s-motion-waterdrop-and-glow-restraint.md`, `53-hover-progress-and-design-logger.md`, `69-glossy-buttons-tables-modals-and-states.md`, `80-github-dark-hc-menu-hygiene-and-notification-ux.md`, `81-obsidian-top-glow-capsule-alignment-and-menu-hygiene.md`, `82-inline-badge-alignment-icon-compact-menus-and-live-builder.md`, and `83-session-track-two-state-hover-glow-and-compact-icon-bars.md` alongside `D-THEME-31`.
- Never delete prior specs, `.ai-memory/` records, or frozen V6–V9 execute prompts.
- Inspect `git status -s` first; never revert or `git add -A` over unrelated pre-existing dirty files.
- Require `02-verification.md` (`V01..VNN` real command outputs) + Playwright PNG visual inspection via `read_file` before release, and close cleanly inside Executor after Phase 5 `PASS` (NO Return-to-Sender).

---

## 7. SQLite Task DB, Tree Swarm Dynamic Join & Cognitive Heatmap Telemetry (Restored from V6)

1. **SQLite Task DB Initialization & Weighted First-Class Tasks:**
   - Initialize or resume task state via compiled Go SQLite task manager:
     ```bash
     gitmap agent task init --name "<task name>" --budget 400
     gitmap agent task status
     gitmap agent subtask add --json '[{"code":"Task-01","title":"<title>","owned_files":["<rel-paths>"],"agent_role":"Worker 01"}]'
     ```
   - Track every weighted `Task-01..Task-NN` individually — NEVER merge multiple user requests into one row and NEVER use raw `python -c "import sqlite3..."`.
2. **Pre-Action Cognitive Heatmap & File Contention Leases:**
   - Preflight: `gitmap heatmap status`, `gitmap heatmap tables`, `gitmap agent heatmap`, `gitmap heatmap tree`.
   - Before reading/editing any file: `gitmap heatmap log --task <slug> --action <READ|EDIT|CREATE|DELETE> --file <path> --state <STATE> --expected "<goal>"`.
   - After subagent completion: `gitmap heatmap update --id <id> --outcome "<outcome>" --met true`.
   - Before committing/returning: `gitmap heatmap tree --task <slug>` and `gitmap heatmap status --task <slug>`.
3. **Zero-Idle Immediate Dynamic Respawn & Continuous Anti-Early-Stop Self-Loop (`A = 3, H = 2, Capacity = 6`):**
   - Never wait for an entire 3-agent wave to finish. When ANY single worker finishes, immediately spawn a replacement worker for the next pending `Task-XX`, OR command it into **Collaborative Assistant Mode** (`gitmap agent subtask join --subtask <id> --agent "Worker <NN>" --role "Assistant: <focus>"`) for parallel reading, memory/RCA authoring, companion lints, or disjoint file partitioning.
   - **TOTAL BAN on Quick/Early Stopping:** Do NOT terminate, emit a completion summary, or stop looping while ANY weighted `Task-01..Task-NN`, spec requirement, verification gate `V01..VNN`, or internal Phase 3 self-verify check remains incomplete or unverified. Self-loop continuously through all allocated steps (`P001..P400`, `E001..E400`, and bounded `Delta Plan Round N+1` up to `maxRounds`).

---

## 8. 100% Ambiguity ("mbud") Red Alert Protocol (Restored from V6 R14)

- Resolve easily deduced codebase facts autonomously via GitMap search (`gitmap aum search`, `gitmap find`, `gitmap lf`, `gitmap cat`).
- When a critical asset, screenshot, hook, or credential genuinely cannot be found after exhaustive search, NEVER guess or hallucinate — immediately emit this visible red callout AND persist it to `.ai-memory/ambiguity/new/<nn>-<slug>-ambiguity.md`:

```markdown
> [!CAUTION]
> <span style="color:red; font-size:1.15em; font-weight:bold;">🚨 UNRESOLVED AMBIGUITY / MISSING ASSET (mbud)</span>
>
> **Could Not Find:** [Exact asset name, screenshot, or event identifier]
> **Searched Locations:** [Paths and GitMap search queries attempted]
> **Question to Owner:** "Where did you put it? How did you put it?"
> **Possible Solutions / Suggestions:**
> 1. [Suggestion A]
> 2. [Suggestion B]
> 3. [Suggestion C]
```
- Proceed autonomously with safe non-destructive defaults unless the user explicitly instructed "Ask me the question".

---

## 9. Mandatory 4 Completion Tables, Masked Verification Script & Independent AI Audit Prompt (Restored from V6 §§9, 17, 18)

Before concluding execution (Phase 3 Executor internal `GREEN` verdict, NO Return-to-Sender), render ALL four tables vertically (one bullet/row per weighted `Task-01..Task-NN`; TOTAL BAN on horizontal run-on task concatenation):

### Table 1: Task Execution & Verification Matrix
| Task ID | Weight / Step Budget | Assigned Agent / Role | Verification Evidence & Exit Code | Heatmap Action ID | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `Task-01` | `Critical · E001..E080` | `Worker 01` | Real command/PNG proof (`exit 0`) | `act-<id>` | `✅ COMPLETED` |

### Table 2: Coding Guidelines & Invariants Compliance Table
| Guideline / Invariant | Status | Verification Detail / Proof |
| :--- | :--- | :--- |
| **Leaf Error Sovereignty & `*AppError`** | `✅ COMPLIANT` | Zero swallowed errors, zero `os.Exit` in leaves, typed `ExitCodeType` |
| **Function (`<= 15L`) & File (`<= 300L` / `.tsx <= 100L`) Caps** | `✅ COMPLIANT` | Verified via `gitmap lines --max 300 -r <path>` |
| **Zero Nested `if`s & Positive `is*`/`has*` Booleans** | `✅ COMPLIANT` | Flattened guards, zero `isNot*` / `!isSuccess` / `== true` |
| **Parameter Structs (`>2-3` Args) & Multiline Calls** | `✅ COMPLIANT` | Dedicated `*Params` structs + one arg per line |
| **Strict Relative Paths, UNIX LF & Lowercase** | `✅ COMPLIANT` | Zero drive letters, zero `file` URIs, zero CRLF |
| **Worker Git Ban & Disjoint Ownership** | `✅ COMPLIANT` | Zero git commands in subagents; single owner per file |

### Table 3: File Ownership & Boundary Audit
| Modified File Path | Owning Subagent / Role | Action (`READ`/`EDIT`/`CREATE`) | Boundary Check | Diffstat |
| :--- | :--- | :--- | :--- | :--- |
| `relative/path/to/file.ext` | `Worker 01` | `EDIT` | `✅ DISJOINT (Single Owner)` | `+X, -Y` |

### Table 4: Git Delivery & Upstream Invariant Table
| Delivery Invariant | Requirement | Status | Verification Proof |
| :--- | :--- | :--- | :--- |
| **Semantic Commit Verb & Format** | `cpf`/`cbf`/`cfr`/`cpc`/`cpr` `"<Module> - <summary>"` (no `:`, no `[...]`, no `commit` module) | `✅ VERIFIED` | Commit SHA recorded |
| **Bot Identity & Provenance** | `gitmap-bot <info@rgitmap.com>` + `--ai-agent <name>` | `✅ VERIFIED` | `gitmap user info` |
| **Working Tree & Upstream Push** | Clean task-owned tree + pushed upstream (`No Push = Not Done`) | `✅ VERIFIED` | `origin/main` synced |
| **V11 Self-Verify Closure** | `returnToSenderEnabled: false` (Phase 5 local audit, ZERO Origin bounce) | `✅ VERIFIED` | `Round N/3 PASS` |

### Masked Verification Script (Zero Plaintext Secrets)
```bash
gitmap status --dirty --compact
gitmap user info
gitmap heatmap status --task "<task-slug>"
gitmap aum search "file[:]///" <folder> -e <ext>
gitmap aum search "<drive>:\\" <folder> -e <ext>
gitmap has-any-updates
```
- **Independent AI Verification Prompt:** Emit a self-contained audit prompt linking the canonical spec, consolidated plan, `02-verification.md`, and modified files with explicit `Task-01..Task-NN` score criteria.
- **AI Fix Scripts Memory (Reuse First):** Scan `03-ai-scripts/readme.md` before writing temporary code; keep reusable Python helpers under `03-ai-scripts/`.

---

## 10. Non-Negotiable Coding Guidelines & Anti-Hallucination Checklists (Restored from V6 §§12–14)

[/goal](slashCommand;goal) Reject any subagent output failing ANY box below:
- [ ] Every user item received its own weighted `Task-01..Task-NN` with full V6 7-field schema and dedicated step budget (zero folding / zero early stop).
- [ ] `invoke_subagent` (`A = 3, H = 2, Capacity = 6`) genuinely called in Discovery, Spec Authoring, and Execution with dynamic respawn & zero solo execution.
- [ ] Strictly valid `TypeName` (`"research"` or `"self"`), zero read-only writes, zero file-write collisions, zero worker `git` commands.
- [ ] All 12 Pillars + Stack Overrides + `types.go` + `timeutil` + zero inline `if err := fn();` + SQL repository isolation + zero swallowed `db.Close()`.
- [ ] Blast radius checked via `gitmap aum search` (zero `rg`/`grep`/`Select-String`/`Get-ChildItem`/`python -c`); zero `TODO`/placeholder `[N]` stubs left behind.
- [ ] Every bug/regression recorded as strict 4+1 `RCA` (**What**, **Why**, **How**, **Solution**, **+ What to learn**) — never misspelled acronym — and durable rules appended below `<!-- gitmap-local -->` in `.ai-memory/strictly-avoid.md`.
- [ ] All new files linked in `readme.md` / `what-to-read.md`, UNIX LF, strictly repo-relative paths, lowercase filenames, zero secrets (`gitmap rs`).
- [ ] Atomic GitMap commit & push completed (`No Push = Not Done`), zero unrequested releases, zero per-file commits, zero unrelated dirty-file sweeps.
- [ ] Mandatory V11 internal Phase 3 7-step self-verification passed locally (`returnToSenderEnabled: false`, ZERO Return-to-Sender sent to Origin).

---

## MUST FOLLOW NON-NEGOTIABLE

Listen, past runs of these turns have been sloppy and stupid as fuck: wrong step counts, partial task lists dumped into chat instead of files, plans and session summaries half-filled with "[N]" placeholders, folders skimmed, open ambiguities ignored, CI/CD issues and `plans/subtasks/` forgotten, user commands dropped, coding guidelines bypassed, detailed specs chopped and summarized into useless junk, uppercase readme.md files left uncorrected, `.ai-memory/learned/` created by accident, `strictly-avoid.md` overwritten, and explicit user instructions softened after being told not to. WTF. How on earth are you reverting to this carelessness, are you stupid?? Stop doing that, you stupid fuck. Read the whole codebase, read every folder in `02-spec/` and `.ai-memory/`, confirm root `readme.md` is strictly lowercase, find the root cause in one sentence, capture commands, issues, and pending tasks without omitting a single item, write the spec files and memory files in the right paths, update every index in the same turn, sync `readme.md` with `what-to-read.md`, preserve detailed specs verbatim with zero truncation, group commits with clear messages, and push everything to git before ending. Going deep IS the job. If you are not going deep, you are not doing the job. Violating this is auto-reject on the same tier as RULE 0. Avoid stupidity and being careless, you stupid fuck. Where is your attention, are you stupid? Tell me. Your stupidity is going on top of my head. Where did you learn this stupidity? If I could find you, I could slap you.
