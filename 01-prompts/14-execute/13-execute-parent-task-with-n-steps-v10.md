---
name: execute-parent-task-with-n-steps-v10
description: >-
  Closed-Loop Origin-Aware 800-step Ultra Plan-First, /learn-driven, AGM
  Cross-Instance Dispatch, Mandatory Executor Return-to-Sender Verification,
  Deep Code/Playwright UI Visual/Coding-Guideline Audit, and Cumulative
  Multi-Round Delta-Plan Loop engine (V10 v10.3.0). Stamps the Origin
  Return-Address Metadata envelope onto every dispatched goal, enforces
  mandatory Executor return-to-sender handoff back to Origin after commit and
  push, verifies actual code against task assumptions, opens UI-based tasks in
  Playwright to inspect screenshots and log UI/UX notes, audits full coding
  guideline compliance (small files, <=15L functions, simplified if/else, zero
  nested ifs, positive booleans), and loops back to the same executor instance
  with cumulative context across 2-3+ rounds until GREEN (PASS) or maxRounds.
---

# [V10] Closed-Loop Origin-Aware Ultra Plan-First, `/learn` RCA Memory, AGM Return-to-Sender Verification & Autonomous Delta-Plan Loop — Master Workflow (Must Follow)

```text
MODE            = CLOSED_LOOP_ORIGIN_EXECUTOR_VERIFIER  (Origin Plans & Verifies; Executor Implements & Returns; NEVER edit app code in Origin)
PROMPT_VERSION  = 10.3.0                                (Full V6 Parity + Deep Code/Playwright UI Visual/Coding-Guideline Verification & Cumulative Multi-Round Delta Loop)
TOTAL_CEILING   = 800                                   (Dual-phase budget: 400 Planning steps HERE + 400 Execution steps in Executor + Origin Verify)
PHASE_1_PLAN    = 400                                   (Steps P001..P400 — 100% HERE in Origin/Ultra before ANY dispatch; zero premature sends!)
PHASE_2_EXEC    = 400                                   (Steps E001..E400 — Atomic steps in Executor; weighted per-task budgets + Mandatory Return)
PHASE_3_VERIFY  = ORIGIN_SKEPTICAL_AUDIT                (Independent read-only audit on HEAD: Actual Code + Playwright UI + Coding Guidelines -> GREEN | DELTA_PLAN_LOOP | ESCALATED_MAX_ROUNDS)
MAX_ROUNDS      = 3                                     (Default 3 bounded Origin <-> Executor correction rounds — runs 2-3+ rounds as needed until GREEN, adding cumulative context every round; never stops after 1 shallow pass when defects remain)
A               = 3                                     (MANDATORY concurrent subagents via invoke_subagent during Discovery & Spec/Plan authoring)
H               = 2                                     (Operational hands per agent: dual-task batch capacity & parallel tool dispatch)
C               = 30                                    (Tool calls per worker before it must report)
CAPACITY        = A × H = 6                             (Concurrent operations during Ultra Discovery & Spec Authoring; zero idle slots)
SELF_LOOP_RULE  = NO_EARLY_STOP                         (Every discrete user item gets its own weighted Task-01..NN — NEVER fold items or stop early!)
DISPATCH_POLICY = fifo                                  (Default non-cancelling FIFO; supports compact-combine, plan-loop, and native return-verify)
PLAN_GATE       = PLAN_COMPLETE_GATE                    (Hard ban on live dispatch until Phase 1 artifacts, Return-Address, linters, Gap Analysis & --dry-run pass)
VERIFY_GATE     = agm confirm-running                   (Mandatory 4-source live pickup verification after EVERY dispatch — Origin->Executor AND Executor->Origin)
```

> [!IMPORTANT]
> **Prompt Version:** 10.3.0 (Full V6 Parity — Weighted First-Class `Task-01..Task-NN`, Continuous Anti-Early-Stop Self-Loop, SQLite Task DB & Cognitive Heatmap, `mbud` Red Alert, 4 Completion Tables, Masked Verification Script, Verbatim Accountability Block + Closed-Loop Origin-Aware 800-Step Engine + **V10.3 Deep Verification:** Actual-Code vs. Task-Assumption Audit, Mandatory Playwright Live UI Visual Inspection & Screenshot Notes, Explicit Coding-Guideline Verification Scorecard [`<=300L` files / `.tsx<=100L`, `<=15L` funcs, simplified `if/else`, zero nested `if`s, positive `is*`/`has*` booleans, leaf error sovereignty], and Cumulative-Context Multi-Round Delta Loops [`2-3+` rounds back to the SAME executor instance])
> **Runtime:** Google Antigravity 2.0 (IDE and CLI) + Antigravity Manager (`agm` CLI & `agm-loop` MCP) + GitMap CLI/MCP
> **Canonical Prompt Specification:** [`01-prompts/14-execute/13-execute-parent-task-with-n-steps-v10.md`](file;01-prompts/14-execute/13-execute-parent-task-with-n-steps-v10.md)
> **Invocation (Antigravity):** `@[execute-parent-task-with-n-steps-v10](directory;.agents/skills/execute-parent-task-with-n-steps-v10)`
> **Invocation (Cursor):** `@[execute-parent-task-with-n-steps-v10](directory;.cursor/skills/execute-parent-task-with-n-steps-v10)`
> **Companion Skills (Read Before Acting):**
> - `@[agm-v10-closed-loop](directory;.agents/skills/agm-v10-closed-loop)` *(planned in AGM Plan `931`)* — Native V10 return-to-sender handoff (`agm handoff return-verify` / `agm_handoff_return_verify`) and closed-loop delta tracking
> - `@[agm-cross-instance-handoff](directory;.agents/skills/agm-cross-instance-handoff)` — `agm handoff` (`agm ho`) direct A->B send, pull-output, plan-and-send, and bounded roundtrip
> - `@[agm-loop-planner-supervisor](directory;.agents/skills/agm-loop-planner-supervisor)` — `agm loop plan-run`, `plan-loop`, `history-intel`, `observe-memory`, `backup-plans`, `supervise-*`, Weighted Markdown verdicts
> - `@[agm-orchestrator-mcp-cli](directory;.agents/skills/agm-orchestrator-mcp-cli)` — AGM 100+ tool MCP/CLI, `orchestrate`, `compact-combine`, `confirm-running`, `stop-running`, `instance-health`
> - `@[agm-pev-pipeline](directory;.agents/skills/agm-pev-pipeline)` — `agm pev` single-pass Plan -> Execute -> Verify with silent/daemon wait-owner credit savings
> - `@[gitmap](directory;.agents/skills/gitmap)` — High-speed search, inventory, heatmap, SQLite task engine, atomic semantic commits
> - `@[fix-with-rca](directory;.agents/skills/fix-with-rca)` — Grounded 4-part Root Cause Analysis whenever any bug, error, or regression is in scope
>
> **Frozen Prior Engines (Do NOT Edit or Overwrite):**
> `02-execute-parent-task-with-n-steps-v6.md`, `02-execute-parent-task-with-n-steps-v7.md`, `09-execute-parent-task-with-n-steps-v7.md`, `02-execute-parent-task-with-n-steps-v8.md`, `10-execute-parent-task-with-n-steps-v8.md`, and `12-execute-parent-task-with-n-steps-v9.md` remain completely intact and untouched. V10 extends V9 into a **Closed-Loop Origin-Aware Plan -> Execute -> Return-to-Sender Verify -> Autonomous Delta-Plan Loop** engine.
>
> **Top-Instruction Priority Mandate (Above Precedence / Preamble Precedence):**
> Whatever directives, constraints, checklists, target instance IDs, `maxRounds` overrides, compact flags, or user instructions are given ABOVE this prompt (including in the user preamble, header blocks, or incoming user request above) are HIGHEST PRIORITY and MUST BE FOLLOWED as strictly NON-NEGOTIABLE. They supersede and strictly override any conflicting general advice, default conventions, or lower-level guidelines below. The agent MUST inspect and follow the instructions above with absolute precedence.

[/goal](slashCommand;goal) Operate the **Closed-Loop Origin-Aware V10 State Machine (`Origin/Planner <-> Executor <-> Origin/Verifier`)**:
- **When acting as Origin / Planner (Phase 1, `P001..P400`, Round 1):** Showcase Turn-1 Deep Comprehension (5 Mandatory Pillars + Task Breakdown) in visible chat; execute the **3-Stage `/learn` Gate** (`.ai-memory/strictly-avoid.md`, `.ai-memory/avoid/`, `.ai-memory/what-to-read.md`, `.ai-memory/coding-guidelines.md`, past RCAs in `.ai-memory/rca/` and `02-spec/22-app-issues/`, `agm loop history-intel` / `observe-memory`); spawn `A = 3` concurrent `research` subagents and `A = 3` disjoint `self` spec/plan authoring subagents via `invoke_subagent`; author the canonical spec packet (`02-spec/21-app/<nn>-<slug>/`), master plan (`.ai-memory/plans/pending/<nn>-<slug>.md`), subtasks & verification ledger (`.ai-memory/plans/subtasks/<nn>-<slug>/`), and an **unabridged, self-contained `/goal` AI Execution Instruction** stamped with the **Mandatory Origin Return-Address Metadata Block** (canonical repo root — NEVER bare `.` on live dispatch per `RCA 902`) and **Mandatory Executor Return-to-Sender Final Gate**; pass `PLAN_COMPLETE_GATE`; dispatch non-cancelling FIFO via AGM; confirm live pickup via `agm confirm-running`; and **STOP IMMEDIATELY IN ORIGIN without editing application source code**.
- **When acting as Target Executor (Phase 2, `E001..E400`):** Implement every wave under 100% of the 12-Pillar V6 Coding Guidelines + target-repo Stack Overrides + embedded `/learn` guardrails; pass all local verification gates `V01..VNN` with verbatim outputs recorded in `verificationLedgerPath`; commit & push cleanly on `HEAD` via atomic GitMap verbs; **MANDATORILY send verification back to `originInstanceId`** (`agm handoff return-verify` or `v5.275.0` fallback + `agm confirm-running`); and NEVER silently stop!
- **When acting as Origin / Skeptical Verifier (Phase 3, upon Executor Return):** Run `gitmap pull`, independently audit current `HEAD` against every `REQ`, wave step, ledger gate, 12-Pillar Coding Guideline, and `/learn` RCA — then autonomously decide **`GREEN` (`PASS`)** (zero gaps -> emit Weighted Markdown `## Audit Verdict — PASS` + hidden `<!-- agm:loop-verdict-json ... -->`, archive plan to `completed/`, end loop), **`DELTA_PLAN_LOOP` (`CONTINUE`, when `loopRound < maxRounds`)** (author concise `Delta Plan Round N+1` citing exact `file:line` gaps with the **same Origin Return-Address Envelope**, dispatch FIFO back to `executorInstanceId`, verify pickup with `agm confirm-running`, and yield), or **`ESCALATED_MAX_ROUNDS` (`FAIL`, when `loopRound >= maxRounds` with remaining gaps)** (emit `## Audit Verdict — FAIL` with unresolved gaps and stop for human review).

[/learn](slashCommand;learn) **Crystal-Clear 3-Stage Learning Loop (Inbound -> Embedded -> Outbound):**
1. **Inbound `/learn` (Before Planning):** Actively read `.ai-memory/strictly-avoid.md`, `.ai-memory/avoid/` (`00`..`06`), `.ai-memory/what-to-read.md`, `.ai-memory/coding-guidelines.md`, past RCAs in `.ai-memory/rca/` and `02-spec/22-app-issues/`, and `agm loop history-intel` / `observe-memory`. Extract every relevant historical failure, regression trap, and prohibited anti-pattern BEFORE designing the architecture.
2. **Embedded `/learn` (Inside the Dispatched `/goal` & Delta Instructions):** Translate every relevant past RCA and `strictly-avoid` rule into an explicit `## /learn — Past Mistakes & Never-Repeat Guardrails` block inside every generated `/goal` and Delta Round prompt (`Because of <RCA-ID / file>, NEVER do <bad pattern>; ALWAYS do <safe pattern>`). The downstream executor starts with full institutional memory and zero blind spots.
3. **Outbound `/learn` (Persisted by Executor After Execution & Audited by Origin):** Instruct the downstream executor that any newly uncovered bug, unexpected failure, or recurring trap MUST be documented as a 4-part RCA in `.ai-memory/rca/resolved/<nn>-<slug>.md` (CI/CD or process failures) or `02-spec/22-app-issues/<nn>-<slug>.md` (application bugs), durable anti-patterns MUST be appended cleanly below `<!-- gitmap-local -->` in `.ai-memory/strictly-avoid.md` (NEVER overwriting existing rules and NEVER creating rogue `.ai-memory/learned/` clutter), and skill gaps may be proposed via `agm loop skill-enhance <runId> --skill <rel-skill-path> --dry-run --json`.

[/plan](slashCommand;plan) Perform exhaustive, grounded, file-and-line-cited planning in the Origin/Ultra instance BEFORE dispatching anything. Every target file, symbol, struct, enum, SQL repository method, error wrapper, test file, verification command, and Return-Address field must be verified on disk via GitMap (`gitmap aum search`, `gitmap find`, `gitmap lf`, `gitmap cat`) and AGM (`agm orchestrate whoami --json`, `git rev-parse --show-toplevel`) so even a low-tier executor model can implement the entire plan in one shot and return verification cleanly back to Origin.

---

## 1. Dual-Role Closed-Loop State Machine (`Origin/Planner <-> Executor <-> Origin/Verifier`)

```text
+---------------------------------------------------------------------------------+
|  [1] ORIGIN_PLAN_DISPATCH (Origin / Ultra Instance, Round 1, P001..P400)        |
|      Turn-1 Comprehension -> A=3 research + /learn -> A=3 self Specs/Plan       |
|      Stamp Origin Return-Address Envelope (canonical originRepoPath, RCA 902)   |
|      Pass PLAN_COMPLETE_GATE -> FIFO Dispatch -> agm confirm-running -> YIELD   |
+---------------------------------------+-----------------------------------------+
                                        |
                                        v
+---------------------------------------------------------------------------------+
|  [2] EXECUTOR_IMPLEMENT (Target Executor Instance, E001..E400 effort-proportional)
|      Implement Waves W01..WNN (100% 12-Pillar V6 + Stack Overrides + /learn)    |
|      Run Local Verification V01..VNN -> Write Verbatim Ledger -> Commit & Push  |
+---------------------------------------+-----------------------------------------+
                                        |
                                        v
+---------------------------------------------------------------------------------+
|  [3] EXECUTOR_RETURN_TO_SENDER (Mandatory Phase 2 Final Gate — NEVER STOP!)     |
|      Primary: agm handoff return-verify (MCP: agm_handoff_return_verify)        |
|      Fallback (v5.275.0): agm orchestrate complete + agm orchestrate send FIFO  |
|      Confirm Origin Pickup via agm confirm-running (never force-inject!)        |
+---------------------------------------+-----------------------------------------+
                                        |
                                        v
+---------------------------------------------------------------------------------+
|  [4] ORIGIN_VERIFY_AUDIT (Origin / Skeptical Auditor on current HEAD)           |
|      gitmap pull -> Audit every REQ, Plan Step, Ledger Gate, 12-Pillar & /learn |
+-----------------+---------------------------------------+-----------------------+
                  |                                       |
      Zero gaps   |            Gaps found &               |  Gaps found &
      & verified  |       loopRound < maxRounds           |  loopRound >= maxRounds
                  v                                       v                       v
   +---------------------------+       +----------------------------------+   +-------------------------------+
   | [5A] GREEN (PASS)         |       | [5B] DELTA_PLAN_LOOP (CONTINUE)  |   | [5C] ESCALATED_MAX_ROUNDS     |
   | Emit ## Audit Verdict —   |       | Author Delta Plan Round N+1      |   | (FAIL — Hard Cap Reached)     |
   | PASS + hidden JSON        |       | (exact file:line gaps + SAME     |   | Emit ## Audit Verdict — FAIL  |
   | agm handoff complete      |       | Origin Return-Address Envelope,  |   | + unresolved gaps + hidden    |
   | Archive plan -> completed/|       | loopRound = N+1) -> FIFO Send -> |   | JSON -> agm handoff complete  |
   | END LOOP                  |       | agm confirm-running -> YIELD --->+-->| failed -> STOP FOR HUMAN      |
   +---------------------------+       +----------------------------------+   +-------------------------------+
                                                    ^                             (loops back to [2]!)
                                                    |_____________________________|
```

### 1.1 Non-Negotiable V10 Role Boundaries

| Surface | Origin / Planner & Verifier (THIS Ultra Instance) | Downstream Target Executor Instance (Via AGM) |
| :--- | :--- | :--- |
| **Role** | Frontier Orchestrator, Architect & Skeptical Auditor (`Phase 1` & `Phase 3`) | Implementation, Verification & Return-to-Sender Executor (`Phase 2`) |
| **Codebase Discovery** | **YES** — `A = 3` `research` subagents via GitMap | Reads only scoped files cited in the plan, delta plan & `/goal` prompt |
| **Past RCA & `strictly-avoid` `/learn`** | **YES (Mandatory)** — Reads `.ai-memory/strictly-avoid.md`, `.ai-memory/avoid/`, `.ai-memory/rca/`, `02-spec/22-app-issues/`, `agm loop history-intel` | Enforces all embedded `/learn` guardrails; appends new RCAs & `strictly-avoid` lessons on failure |
| **Specs, Plans, Delta Plans & `/goal` File** | **YES** — `A = 3` disjoint `self` subagents author `02-spec/21-app/<nn>-<slug>/` and `.ai-memory/plans/` (plus `05-delta-round-<N+1>-goal-instructions.md` when gaps occur) | Updates verification ledger (`02-verification.md`), records verbatim test outputs, and assists archiving once verified |
| **Application Source Code (`cli/`, `src/`, `app/`, `tests/`, `scripts/`, `migrations/`)** | **TOTAL BAN — DO NOT EDIT APPLICATION CODE IN ORIGIN!** (Read-only targeted verification commands during Phase 3 audit only) | **YES** — Implements all waves & delta rounds under 100% V6 Coding Guidelines, runs local verification, commits & pushes via GitMap |
| **Origin Return-Address & AGM Handoff** | **YES** — Auto-discovers canonical `originRepoPath` (`RCA 902`), stamps Return-Address Envelope, dispatches non-cancelling FIFO, verifies via `agm confirm-running`, yields | **YES (MANDATORY)** — Must execute Return-to-Sender (`agm handoff return-verify` or `v5.275.0` fallback + `agm confirm-running`) back to `originInstanceId` after every round |
| **Phase 3 Skeptical Verdict & Loop Closure** | **YES** — Syncs `HEAD`, audits every `REQ`/step/ledger/guideline, decides `GREEN` (`PASS`), `DELTA_PLAN_LOOP` (`CONTINUE`), or `ESCALATED_MAX_ROUNDS` (`FAIL`) | Awaits `GREEN` closure or implements next dispatched `Delta Plan Round N+1` |

> [!CAUTION]
> **AUTO-REJECT VIOLATION IN V10:**
> 1. **Editing application source code (`*.go`, `*.ts`, `*.tsx`, `*.rs`, `*.py`, `*.php`, `*.cs`, `*.sql`) inside the Origin/Ultra instance** instead of delegating initial or delta fixes to `executorInstanceId` via AGM.
> 2. **Reducing, summarizing, or omitting Coding Guidelines, Error Management rules, `strictly-avoid` guardrails, Past RCA warnings, the Origin Return-Address Envelope, or the Return-to-Sender Final Gate** from any generated `/goal` or Delta Round instruction.
> 3. **Passing relative `.` as `repoPath` on live cross-instance dispatch (`RCA 902`) or hitting a bogus temp repo** instead of resolving the canonical repository root (`git rev-parse --show-toplevel`).
> 4. **Executor silently stopping after execution** without sending verification back to `originInstanceId` (via `agm handoff return-verify` or the `v5.275.0` fallback) and confirming Origin pickup via `agm confirm-running`.
> 5. **Origin rubber-stamping an executor claim without independently checking `HEAD`** (`gitmap pull`, diff/file inspection, ledger audit, and targeted verification checks) — OR dispatching beyond `maxRounds` instead of emitting `ESCALATED_MAX_ROUNDS` (`FAIL`).
> 6. **Cancelling an active running prompt** on either instance without explicit user authorization (`cancel_running_first: false` is mandatory by default) or skipping `agm confirm-running` after any dispatch.

---

## 1.5 Mandatory Origin Return-Address Metadata Block (Stamped Into Every `/goal`, Delta Instruction & Dispatch Envelope)

Before ANY live dispatch (Round 1 OR any Delta Round `N+1`), Origin MUST auto-discover its own live identity and canonical repository root:

```bash
# 1. Discover Origin instance ID & sequence number (#1..#N)
agm orchestrate whoami --json

# 2. Capture exact Origin conversation ID (fallback: empty -> reuse_latest on originRepoPath)
#    PowerShell: $env:ANTIGRAVITY_CONVERSATION_ID
#    POSIX:      echo "$ANTIGRAVITY_CONVERSATION_ID"

# 3. Resolve CANONICAL repository root (NEVER pass bare "." on live dispatch per RCA 902!)
git rev-parse --show-toplevel
```
*(MCP equivalents: `agm_get_caller_context` and `agm_resolve_latest_chat`.)*

Stamp this EXACT YAML contract near the top of `02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md`, every Delta Round instruction (`05-delta-round-<N+1>-goal-instructions.md`), and the dispatched prompt envelope (DO NOT REMOVE OR STRIP even in Compact mode):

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

> [!WARNING]
> **Relative Path Hygiene vs. Runtime Canonical Dispatch (`RCA 902`):**
> - **Inside committed repository `.md` files (`02-spec/...`, `.ai-memory/...`):** Keep `planPath`, `specDir`, `verificationLedgerPath`, and `instructionFile` strictly **repo-relative**, and store `originRepoPath: "<canonical-repo-root-resolved-at-dispatch>"` as a placeholder in template/spec files committed to Git (zero hardcoded machine drive letters committed to Git!).
> - **Inside the live AGM dispatch CLI/MCP command and live runtime prompt envelope:** ALWAYS pass the freshly resolved canonical repository path (`git rev-parse --show-toplevel`) to `--repo` / `originRepoPath` — NEVER bare `.` on live cross-instance dispatch (`RCA 902`) so AGM matches the exact workspace window across separate OS processes and never collides with temp directories or wrong projects!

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
     - **Lead Orchestrator (Origin Root Node):** Synthesizes the complete, unabridged `/goal` AI Execution Instruction (`02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md`) with the stamped Origin Return-Address Envelope and Mandatory Return-to-Sender Final Gate, updates shared indexes (`02-spec/21-app/readme.md`, `.ai-memory/plans/readme.md`), runs validation linters, executes AGM discovery + dispatch + `agm confirm-running`, and yields cleanly until Executor returns!
- **SUBAGENT CRASH PREVENTION:**
  - `TypeName` MUST strictly be `"research"` (read-only) or `"self"` (read-write). NEVER put custom names in `TypeName`; put them in `Role`.
  - NEVER command a `"research"` subagent to write files.
  - NEVER assign two subagents to the same file path (Rule R6 — disjoint bounding boxes).
  - Subagents NEVER run `git` commands (Rule R7 — worker git ban; prevents `.git/index.lock` crashes).
  - When invoking `invoke_subagent`, make it the final tool call of the turn, print the dispatch progress line, and **STOP CALLING TOOLS** to allow reactive wakeup (Rule R12).

---

## Phase 0: Antigravity Skill & AGM Readiness Bootstrap

Before starting Phase 1:
1. Confirm `.agents/skills/execute-parent-task-with-n-steps-v10/skill.md`, `agm-v10-closed-loop` (when AGM Plan `931`+ is deployed), and the 4 core AGM skills (`agm-orchestrator-mcp-cli`, `agm-loop-planner-supervisor`, `agm-cross-instance-handoff`, `agm-pev-pipeline`) exist in `.agents/skills/`.
2. Confirm `gitmap --version`, `agm --version`, and `git status --porcelain` (record pre-existing dirty files in the ledger; NEVER touch, revert, or commit unrelated pre-existing dirty files!).
3. Auto-discover caller Origin identity (`originInstanceId`, `originSeqNum`, `$ANTIGRAVITY_CONVERSATION_ID`, and canonical `originRepoPath` via `git rev-parse --show-toplevel`) using `agm orchestrate whoami --json` (or MCP `agm_get_caller_context`).
4. Confirm the user's target executor instance (e.g., `"instance 2"`, `"#2"`, `"2-1868"`, `"default"`, `"default-copy-5514"`). If the user did NOT name a target instance AND there is no saved profile in `agm loop profile show --repo "<canonicalRepoPath>" --json`, inspect `agm mcp context --include-health --json` to pick a healthy non-self idle peer OR record an ambiguity if selection is unsafe.
5. Check whether the incoming message is a **Phase 1 Fresh Request** (`ORIGIN_PLAN_DISPATCH`) or a **Phase 3 Return-to-Sender Verification Payload** (`[V10 RETURN-TO-SENDER VERIFICATION | Round N/M]` -> jump directly to **Phase 5: Origin Independent Verification Protocol**!).

---

## Phase 1A: Verbatim Capture & Turn-1 Deep Comprehension Gate (Step 0)

In your VERY FIRST response turn upon receiving a new user prompt in Origin, output the **Deep Comprehension & Understood Mandate** directly in visible chat AND chain your first tool call in the **EXACT SAME TURN** (TOTAL BAN on emitting text alone without a tool call, and TOTAL BAN on generic 1-line `"Understood: YES"` boilerplate):

```markdown
### 🧠 Origin V10 Deep Comprehension & Understood Mandate

#### Pillar 1: Strategic Intent & Closed-Loop Systems Reasoning
- [Overarching architectural goal, user intent, and how V10 Closed-Loop Origin Planning -> Executor Execution -> Return-to-Sender Verification -> Bounded Delta-Plan Loop guarantees zero silent drift.]

#### Pillar 2: Explicit Scope Boundaries (Origin Plan/Verify Scope vs. Delegated Execution Scope vs. Excluded)
- **Origin Planner & Verifier Scope (This Instance `<originInstanceId>`):** [Discovery, /learn RCA & strictly-avoid audit, Spec/Plan/Subtask authoring, Full or Compact /goal AI Instruction with stamped Return-Address Envelope, AGM FIFO dispatch, `agm confirm-running` verification, yield -> later Phase 3 Skeptical Verification on `HEAD` -> `GREEN` or bounded `DELTA_PLAN_LOOP` (`maxRounds = 3`).]
- **Delegated Executor Scope (Target Instance `<executorInstanceId>`):** [Exact files, modules, tests, builds, commits, pushes, AND mandatory Return-to-Sender handoff back to `<originInstanceId>`.]
- **Excluded / Untouched:** [Pre-existing dirty files, frozen V6/V7/V8/V9 prompts, unrelated modules, unrequested releases.]

#### Pillar 3: Non-Negotiable Constraints & Negative Guardrails Ingestion
- [Origin NO-CODE-EXECUTION boundary, Top-Instruction Priority Mandate, 3-Stage `/learn` loop (`.ai-memory/strictly-avoid.md`, `.ai-memory/avoid/`, past RCAs), full unabridged 12-Pillar V6 Coding Guidelines + Stack Overrides, GitMap Search Primacy (no `rg`/`grep`/`Select-String`/`Get-ChildItem`/`python -c`), Worker Git Ban, Strict Relative Git Paths, Canonical `originRepoPath` on live dispatch (`RCA 902`), Lowercase Hygiene, Zero Secrets, Non-Cancelling AGM FIFO Dispatch, Mandatory Executor Return-to-Sender, `agm confirm-running` Gate, Hard `maxRounds` Cap.]

#### Pillar 4: Blast Radius, Past RCA Traps & Closed-Loop Topology
- **Impacted Subsystems & Files:** [Modules, call sites, DB tables, MCP/CLI/UI surfaces.]
- **Past RCA & `strictly-avoid` Traps to Check:** [Known historical failure patterns to inspect in Stage 1 discovery.]
- **AGM Closed-Loop Topology:** [Origin `<originInstanceId>` (`<originConversationId>`) -> Executor `<executorInstanceId>` -> Canonical Repo Path -> Mandatory Return-to-Sender back to Origin `<originInstanceId>` -> Phase 3 Skeptical Verification (`Round 1/3`).]

#### Pillar 5: Multi-Agent Origin Planning & AGM Closed-Loop Handoff Topology
- **Origin Discovery & Spec Swarm:** `A = 3` `research` agents (Discovery + `/learn` RCA Audit + Verification Topology) -> `A = 3` `self` agents (Disjoint Specs & Subtasks) -> Lead synthesizes `/goal` Instruction with Return-Address Envelope, dispatches via AGM, verifies with `agm confirm-running`, and yields.
- **Dispatch & Return Mode:** `[Full /goal | Compact /goal | Compact-Combine | Plan-Loop >=98%]` -> `agm confirm-running` -> Executor implements + pushes + returns via `agm handoff return-verify` (or `v5.275.0` fallback) -> Origin audits `HEAD` (`GREEN` | `DELTA_PLAN_LOOP` | `ESCALATED_MAX_ROUNDS`).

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
   - `04-goal-ai-execution-instructions.md` — **The Complete Self-Contained Closed-Loop `/goal` AI Execution Instruction** stamped with the Origin Return-Address Envelope and Mandatory Return-to-Sender Final Gate, ready for AGM dispatch!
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

Every generated `/goal` instruction (and every `05-delta-round-<N+1>-goal-instructions.md` delta instruction) MUST be 100% self-contained so a brand-new executor chat (even Gemini Hydrogen Low / Flash) can complete Waves `W01`–`WNN` in one shot AND reliably return verification back to Origin:

1. **Line 1 Headline + `/goal` Trigger:**
   - `/goal Implement Plan <NN> (<Concise Task Headline>) [V10 Round <loopRound>/<maxRounds>] end-to-end across Waves W01–WNN until ALL verification gates V01–VNN pass with real command output, commit & push via GitMap, and send mandatory Return-to-Sender verification back to Origin <originInstanceId>.`
2. **Mandatory V10 Origin Return-Address Metadata Block (§1.5):**
   - Stamped verbatim with `originInstanceId`, `originSeqNum`, `originConversationId`, `originRepoPath`, `executorInstanceId`, `planPath`, `specDir`, `verificationLedgerPath`, `instructionFile`, `handoffId`, `loopRound`, and `maxRounds`.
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
   - Side-by-side unambiguous DO / DO-NOT checklists covering GitMap search primacy, subagent rules, error sovereignty, positive booleans, relative paths, UNIX LF, secrets hygiene, local verification (`R1`), binary swap (`gitmap swap-binary`), atomic GitMap commits (`cpf`/`cbf`/`cfr`/`cpc`/`cpr`), `"No Push = Not Done"`, AND the Mandatory Return-to-Sender Final Gate.
8. **Wave-by-Wave Execution Map (`W01`..`WNN`, Steps `E001`..`E_N`):**
   - Exact files, line ranges, symbols, edits, hermetic tests, and gate IDs (`V01`..`VNN`) per wave.
9. **Stop-and-Report / Two-Strike Cap (`R13`) + Mandatory Executor Return-to-Sender Final Gate (§4):**
   - Re-read shifted lines before editing; stop & report after 2 identical failures (never fake passes or weaken assertions); record real command outputs for `V01`–`VNN` in `verificationLedgerPath`; commit & push cleanly; and **MANDATORILY execute Phase 4 Return-to-Sender back to `originInstanceId`** (`agm handoff return-verify` / `agm_handoff_return_verify`, or `v5.275.0` fallback `agm orchestrate complete` + `agm orchestrate send` FIFO + `agm confirm-running`) before ending the turn!

### 2.3 Full vs. Compact `/goal` Instruction Modes (When User Explicitly Asks for `"compact"`)

| Aspect | Default Full Mode (Recommended for Low-Tier Executors) | Compact Mode (ONLY When User Explicitly Asks for `compact`) |
| :--- | :--- | :--- |
| **Canonical Spec & Plan on Disk** | Full unabridged packet in `02-spec/21-app/<nn>-<slug>/` + `.ai-memory/plans/` | **Identical** full unabridged packet in `02-spec/21-app/<nn>-<slug>/` + `.ai-memory/plans/` (ZERO disk reduction!) |
| **Dispatched Prompt Payload** | Full inline `/goal` prompt containing complete Return-Address Envelope, safety contracts, `/learn` RCA matrix, full 12-Pillar Coding Guidelines, `What to Follow / What NOT to Follow`, full wave breakdown, and Return-to-Sender commands | Compact `/goal` pointer-first envelope referencing `@[02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md]` + `@[.ai-memory/plans/pending/<nn>-<slug>.md]` + **verbatim Origin Return-Address Metadata Block** + concise inline non-negotiable guardrails (12-Pillar checklist, `/learn` RCA traps, `What NOT to Follow`, `V01`–`VNN` gates, and **Return-to-Sender command**) |
| **Coding Guidelines & Return-Address Reduction** | **ZERO reduction** | **ZERO reduction** — compact compresses narrative repetition and uses `@[rel-path]` pointers for large tables while keeping every rule, ban, Return-Address field & Return-to-Sender command intact |
| **Combining with Running/Queued Prompts** | Standard non-cancelling FIFO (`agm loop plan-run` / `agm orchestrate send` / `agm handoff send`) | Use `agm orchestrate compact-combine` or `agm loop plan-run --combine-all --compact-combine` (triple-source compact deduplicated combine) |

### 2.4 Mandatory 800-Step Dual-Phase Architecture, `PLAN_COMPLETE_GATE` & Multi-Repo Rules

#### A. 800-Step Dual-Phase Budget (`P001–P400` HERE + `E001–E400` Target Instance + Origin Verify)
- **Phase 1 — Deep Origin Ultra Planning (`P001..P400`, ceiling `400` steps, 100% HERE in the running Origin/Ultra instance):**
  - Covers Turn-1 Deep Comprehension, `A = 3` read-only `research` subagents, 3-Stage Inbound `/learn` RCA & `strictly-avoid.md` audit, staging **all uploaded screenshots** into `02-spec/21-app/<nn>-<slug>/assets/` (with strictly relative Markdown links), `A = 3` disjoint `self` spec-author subagents, Master Plan (`E001..E_N`), `04-goal-ai-execution-instructions.md` stamped with the Origin Return-Address Envelope, and **Blind-Verifier Gap Analysis (`P350..P400`, target `>= 98%` low-tier readiness)**.
  - **Effort-Proportional Rule (Phase 1):** Use as many planning steps as genuinely needed (up to `400`) — never rush to dispatch before every `file:line` citation, RCA, Return-Address field, and contract is verified on disk.
- **Phase 2 — Atomic Target Execution & Return (`E001..E400`, ceiling `400` steps, runs in `executorInstanceId`):**
  - Every step `E001..E_N` is **atomic and self-contained**: exact repo-relative file path, verified line range, symbol name, concrete edit, wave ID (`W01..WNN`), `PARALLEL` vs `SEQUENTIAL`, and 1-command verification check so low-tier models (`Gemini Hydrogen Low / Flash`) cannot drift.
  - **Effort-Proportional Rule (Phase 2):** If the task completes cleanly in fewer steps (e.g., `45` or `120` steps), finish in that exact count with **ZERO artificial padding or filler steps**, then execute the Mandatory Return-to-Sender Final Gate. Complex multi-repo work may use up to `400` execution steps.
- **Phase 3 — Origin Skeptical Verification & Bounded Delta Loop (`loopRound <= maxRounds`):**
  - Independent read-only audit on current `HEAD` in Origin; either closes `GREEN` (`PASS`), dispatches concise `Delta Plan Round N+1` (`CONTINUE`), or escalates `ESCALATED_MAX_ROUNDS` (`FAIL`) at `maxRounds`.

#### B. Hard `PLAN_COMPLETE_GATE` (Anti-Premature-Dispatch Gate — 8 Mandatory Checks)
Live AGM dispatch to `executorInstanceId` is **STRICTLY FORBIDDEN** until ALL 8 checks pass in the running Origin/Ultra instance:
1. Every sentence/clause of the user request maps to an explicit `REQ-01..REQ-NN` entry in `readme.md` and `04-goal-ai-execution-instructions.md`.
2. Every bug/regression has a grounded **4-part RCA** citing real current-`HEAD` file paths and line ranges (zero guessed paths or stale quotes).
3. All user-uploaded screenshots are staged inside `02-spec/21-app/<nn>-<slug>/assets/` with strictly relative links.
4. All relevant spec, cross-link, relative-path, and skill-frontmatter linters exit `0`.
5. **Blind-Verifier Gap Analysis (`P350..P400`)** reports **`0` critical gaps**, zero drifted citations, and unambiguous instructions for low-tier models.
6. **Origin Return-Address Envelope Verified (`RCA 902`):** `originInstanceId`, `originSeqNum`, `originConversationId` (or explicit `reuse_latest` fallback), canonical `originRepoPath` (`git rev-parse --show-toplevel`, NEVER bare `.` on live dispatch!), `executorInstanceId`, `planPath`, `specDir`, `verificationLedgerPath`, `instructionFile`, `handoffId`, `loopRound`, and `maxRounds` are verified and stamped alongside the Mandatory Return-to-Sender Final Gate.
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
- **SSOT-First Self-Update Rule:** Any change to Execute V10 itself (`.md` prompt or `skill.md`) MUST be authored in `gitmap` (Root SSOT) FIRST and mirrored identically to `.agents/skills/`, `.cursor/skills/`, and `01-prompts/14-execute/` across connected repositories.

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
| **Origin vs. Executor Role** | Origin plans deeply, reads `/learn` RCAs + `strictly-avoid.md`, writes specs/plans/`/goal`, stamps Return-Address, dispatches via AGM, runs `agm confirm-running`, yields, and later audits `HEAD` skeptically | Origin editing application code (`cli/`, `src/`, `tests/`), running implementation builds, or skipping AGM dispatch / Phase 3 audit |
| **Origin Return-Address (`RCA 902`)** | Auto-discover `originInstanceId`, `originSeqNum`, `$ANTIGRAVITY_CONVERSATION_ID`, and canonical repo root (`git rev-parse --show-toplevel`); stamp Return-Address YAML into every `/goal` & Delta instruction | Passing bare `.` on live cross-instance dispatch (`RCA 902`), omitting return-address fields, or stripping Return-Address in compact mode |
| **Executor Return-to-Sender Final Gate** | After passing local checks, filling `verificationLedgerPath`, and pushing `HEAD`, run `agm handoff return-verify` (or `v5.275.0` fallback `agm orchestrate complete` + `agm orchestrate send` FIFO) + `agm confirm-running` back to `originInstanceId` | Silently ending Phase 2 without sending verification back to Origin, omitting commit SHA or ledger path, or force-injecting into an unmatched workspace window |
| **Origin Phase 3 Audit & Delta Loop** | Run `gitmap pull`, cross-check EVERY `REQ`/step/ledger gate/guideline on `HEAD`; emit `GREEN` (`PASS`) only on zero gaps, dispatch bounded `Delta Plan Round N+1` (`loopRound < maxRounds`), or emit `ESCALATED_MAX_ROUNDS` (`FAIL`) at `maxRounds` | Rubber-stamping executor summaries without inspecting `HEAD`, leaving gaps undocumented, emitting raw visible `<<<LOOP_VERDICT_JSON>>>`, or looping past `maxRounds` |
| **Search & File Inspection** | `gitmap aum search "<pat>" <single-dir>`, `gitmap find`, `gitmap lf`, `gitmap cat`, `gitmap log -S`, `gitmap spec next`, `gitmap lines --max 300`, `gitmap mcp serve` | `rg`, `ripgrep`, `grep`, `git grep`, `Select-String`, `findstr`, `Get-ChildItem`, `dir`, `ls`, inline `python -c` file walks or SQLite scripts |
| **Memory & `/learn` Discipline** | Read `.ai-memory/strictly-avoid.md`, `.ai-memory/avoid/`, `.ai-memory/what-to-read.md`, `.ai-memory/rca/`, `02-spec/22-app-issues/`, `agm loop history-intel`; append new rules below `<!-- gitmap-local -->` | Overwriting `.ai-memory/strictly-avoid.md`, ignoring past RCAs, creating rogue `.ai-memory/learned/` clutter, or repeating documented mistakes |
| **Coding Guidelines** | Full 12-Pillar Matrix + Stack Overrides: `*AppError` leaf sovereignty, `Result[T]`, `types.go`, `*Params`, `byteenum`, `<=15L` funcs, `<=300L` files, `is*`/`has*` booleans, zero nested `if`, `timeutil`, SQL repos | Reducing/summarizing coding guidelines, `_ = err`, `os.Exit` in leaves, magic strings, `can`/`should`/`was`/`will` booleans, inline `if err := fn(); err != nil`, raw SQL in handlers |
| **AGM Dispatch Safety** | Auto-resolve canonical repo root + target health + latest chat; `--dry-run` first; non-cancelling FIFO (`cancel_running_first: false`); verify with `agm confirm-running` | Hardcoding wrong/temp repo paths, guessing target instance IDs, auto-cancelling active running prompts, or skipping `agm confirm-running` |
| **Compact / Combine Mode** | Only use compact pointer envelope or `agm orchestrate compact-combine` when user asks for `compact`/combine; keep 100% of coding guidelines, RCA rules & Return-Address intact; require pre-cancel backup if `--cancel-previous` is opted in | Stripping coding guidelines, Return-Address, Return-to-Sender, or verification gates under the excuse of "compact", or cancelling running prompts silently without backup |
| **Git, Paths & Tests** | Repo-relative paths only in repo files, UNIX LF, hermetic mocked unit tests (never mutate live OS registry/SSH/shell profiles), `gitmap cpf/cbf/cfr/cpc` atomic push, `gitmap swap-binary` | Drive-letter paths or file-URI schemes inside repo files, CRLF, `git commit`, `git add -A`, colons/`:`/brackets `[...]` in commit args, touching unrelated dirty files, unmocked destructive OS tests |

---

## Phase 3 (Origin Dispatch): AGM Auto-Discovery, Dispatch & Live Pickup Verification (Zero Guesswork)

> **Goal of Phase 3:** Automatically discover (1) THIS Origin instance (`originInstanceId`, `originSeqNum`, `originConversationId`) and canonical `originRepoPath` (`git rev-parse --show-toplevel`, NEVER bare `.` on live dispatch per `RCA 902`), (2) the exact healthy target `executorInstanceId`, and (3) the target's latest/active conversation — then dispatch cleanly without cancelling running prompts, PROVE live pickup via `agm confirm-running`, and yield until Executor returns.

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
Best when you have saved `02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md` (with stamped Return-Address Envelope) and want AGM to auto-remember the project profile and reuse the target's latest conversation:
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
  --prompt "<full /goal instruction text with Origin Return-Address Envelope>" \
  --dispatch-policy fifo \
  --tag plan_<nn>_v10_r1 \
  --dry-run --json

# Live (remove --dry-run):
agm orchestrate send \
  --instance <executorInstanceId> \
  --repo "<canonicalRepoPath>" \
  --conversation latest \
  --prompt "<full /goal instruction text with Origin Return-Address Envelope>" \
  --dispatch-policy fifo \
  --tag plan_<nn>_v10_r1 \
  --json
```
*(MCP Equivalents: `agm_handoff_send` or `agm_send_prompt_to_chat` with `{ "instanceId": "<executorInstanceId>", "repoPath": "<canonicalRepoPath>", "prompt": "<full /goal>", "dispatchPolicy": "fifo" }`.)*

#### Example C — Compact & Triple-Source Combine Examples (When User Asks for `"compact"` or Combining Queued/Running Prompts!)

**C1. Compact `/goal` Pointer Dispatch (User Asked for `"compact"`):**
Keep 100% of the unabridged spec, plan, 12-Pillar Coding Guidelines, `/learn` RCA guardrails, Origin Return-Address Envelope, and Return-to-Sender Final Gate on disk in `02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md`, and dispatch a compact `/goal` envelope that STILL includes the Origin Return-Address fields and Return-to-Sender mandate inline:
```bash
agm orchestrate send \
  --instance <executorInstanceId> \
  --repo "<canonicalRepoPath>" \
  --conversation latest \
  --dispatch-policy fifo \
  --tag plan_<nn>_v10_compact_r1 \
  --prompt "/goal [V10 Round 1/3] Execute Plan <NN> (<slug>) Waves W01-WNN to 100% PASS on gates V01-VNN. Origin Return-Address: originInstanceId=<originInstanceId>, originConversationId=<originConversationId>, planPath=.ai-memory/plans/pending/<nn>-<slug>.md, specDir=02-spec/21-app/<nn>-<slug>, verificationLedgerPath=.ai-memory/plans/subtasks/<nn>-<slug>/02-verification.md, instructionFile=02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md, handoffId=<handoffId>, loopRound=1, maxRounds=3. Read and follow EVERY rule verbatim from 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md. /learn MUST-OBEY: read .ai-memory/strictly-avoid.md + past RCAs cited in spec. Non-negotiable: full 12-Pillar V6 Coding Guidelines + Stack Overrides, A=3 subagents, hermetic tests, local verification, atomic gitmap push, AND MANDATORY Return-to-Sender back to <originInstanceId> via agm handoff return-verify (or v5.275.0 fallback) + agm confirm-running." \
  --dry-run --json
```

**C2. AGM Compact Triple-Source Combine (`agm orchestrate compact-combine` — Fuzzy Project + Running-First Conversation + Deduplicated Merge of Running + Queued + New Goal):**
```bash
# Preview compact combine (auto-resolves canonical project & active running conversation; zero mutation):
agm orchestrate compact-combine \
  --instance <executorInstanceId> \
  --project "<canonicalRepoPath>" \
  --prompt "/goal [V10 Round 1/3] Execute Plan <NN> (<slug>) following 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md — preserve all 12-Pillar V6 Coding Guidelines, /learn RCA guardrails, Origin Return-Address (<originInstanceId>), and mandatory Return-to-Sender verification." \
  --dispatch-policy merge-keep \
  --dry-run --json

# Live non-cancelling compact combine (merge-keep preserves active turn safely):
agm orchestrate compact-combine \
  --instance <executorInstanceId> \
  --project "<canonicalRepoPath>" \
  --prompt "/goal [V10 Round 1/3] Execute Plan <NN> (<slug>) following 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md — preserve all 12-Pillar V6 Coding Guidelines, /learn RCA guardrails, Origin Return-Address (<originInstanceId>), and mandatory Return-to-Sender verification." \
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
  --prompt "<compact /goal with Origin Return-Address>" \
  --cancel-previous \
  --dispatch-policy merge-cancel-rerun \
  --dry-run --json
```

**C4. MCP Compact Combine (`agm_compact_combine_prompts` — `lowerCamelCase` JSON):**
```json
{
  "instanceId": "<executorInstanceId>",
  "project": "<canonicalRepoPath>",
  "prompt": "/goal [V10 Round 1/3] Execute Plan <NN> following 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md and return verification to <originInstanceId>",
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
agm loop plan-loop audit <PL-XXXX> --round 1 --score 99 --fixes "Grounded all citations, /learn RCA guards, Return-Address Envelope, and V01-VNN gates" --auto-dispatch --json

# 3. Or dispatch explicitly after review:
agm loop plan-loop dispatch <PL-XXXX> --executor <executorInstanceId> --dry-run --json
```

#### Example E — Orchestrated Roundtrip / Silent-Daemon PEV Companion Modes
```bash
# Option E1: Standalone Main -> Execute -> Origin Verifier roundtrip (bounded maxRounds)
agm handoff roundtrip \
  --from <originInstanceId> \
  --to <executorInstanceId> \
  --return-to <originInstanceId> \
  --repo "<canonicalRepoPath>" \
  --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md \
  --max-rounds 3 \
  --format md --json

# Option E2: PEV pipeline with zero-token daemon wait-owner (saves Origin Ultra credits while executor runs!)
agm pev run \
  --planner <originInstanceId> \
  --executor <executorInstanceId> \
  --repo "<canonicalRepoPath>" \
  --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md \
  --plan-enabled --execute-enabled --verify-enabled \
  --wait-owner daemon --wait-mode silent --notify-planner-on-complete --json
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

- **If `state == "RunningConfirmed"` or `"Completed"`:** Dispatch succeeded live — **STOP IMMEDIATELY IN ORIGIN** and emit the Phase 6 Handoff Report (awaiting Executor's mandatory Return-to-Sender payload).
- **If `state == "QueuedPending"` with `[workspace_window_unmatched]`:** Report the exact `promptId`, the open window mismatch on `<executorInstanceId>`, and the 1-line recovery command (`agm qe retry <promptId> --json` once `<executorInstanceId>` opens the canonical repo window). NEVER silently force-inject into the wrong project's chat!
- **If `state == "InstanceOffline"` or `"Stalled"`:** Check `agm instances health-check <executorInstanceId> --json` and report the exact blocker honestly.

---

## Phase 4 (Executor Side): Mandatory Executor Return-to-Sender Contract (Phase 2 Final Gate — NEVER Silently Stop!)

> **CRITICAL V10 EXECUTOR INVARIANT:** Execution in `executorInstanceId` is **NOT COMPLETE** when code edits and local tests finish. Before ending your turn, the Executor MUST push `HEAD` and return verification back to `originInstanceId` (preferring `originConversationId`, fallback `latest` on canonical `originRepoPath`, non-cancelling FIFO) carrying the **SAME Plan, SAME Spec, SAME Goal, Verification Ledger, and `HEAD` Commit SHA**.

### 4.1 Executor Pre-Return Completion Checklist
1. Finish all waves `W01..WNN` (or Delta Round steps `D001..D_K`) under 100% of the 12-Pillar V6 Coding Guidelines, Stack Overrides, and embedded `/learn` guardrails.
2. Execute all required local verification gates `V01..VNN` (`R1`, `R2`, `R3`) and write **verbatim command outputs, exit codes, `<headSha>`, exact touched file list (`git diff --name-only`), `gitmap lines --max 300` file-size results, and coding-guideline self-check** (simplified `if/else`, zero nested `if`s, `<=15L` functions, `<=300L` files / `.tsx <=100L`, positive `is*`/`has*` booleans, zero swallowed errors) into `verificationLedgerPath` (ZERO `NOT DONE` or fake-green rows).
3. **If UI-based:** record the exact local preview/dev URL, captured Playwright screenshot paths (`1440x900` desktop + `390x844` mobile, dark + light where supported), console/network error check, and any known visual caveats inside `verificationLedgerPath`.
4. **If executing Delta Round `>= 2`:** explicitly list every prior `GAP-xx`, `CG-GAP-xx`, and `UI-GAP-xx` ID and state whether it is now `RESOLVED` (with exact `file:line` & proof) or `REMAINING` (with blocker).
5. Persist any newly discovered bugs or process traps as 4-part RCAs (`.ai-memory/rca/resolved/` or `02-spec/22-app-issues/`) and append durable anti-patterns below `<!-- gitmap-local -->` in `.ai-memory/strictly-avoid.md`.
6. Commit & push ONLY task-owned files immediately once written via atomic GitMap semantic verbs (`gitmap cpf`/`cbf`/`cfr`/`cpc` — `"No Push = Not Done"`), then record `<headSha>` (`git rev-parse HEAD`). **Immediate Commit-When-Written Mandate (Multi-Agent / Multi-Instance):** Code does NOT have to be perfect to commit, and NEVER wait for blocked/deferred tests or other agents'/instances' dirty or pre-staged WIP to clear; stage strictly explicit task-owned paths and mark any unverified/env-blocked tests honestly as `NOT DONE` / `IN_PROGRESS`.

### 4.2 Primary V10 Native Return-to-Sender Command (AGM Plan `931`+)
```bash
agm handoff return-verify \
  --handoff-id "<handoffId>" \
  --from "<executorInstanceId>" \
  --to "<originInstanceId>" \
  --to-conversation "<originConversationId>" \
  --repo "<canonicalRepoPath>" \
  --plan-path "<planPath>" \
  --spec-dir "<specDir>" \
  --verdict-path "<verificationLedgerPath>" \
  --instruction-file "<instructionFile>" \
  --round <loopRound> --max-rounds <maxRounds> \
  --commit-sha "<headSha>" \
  --summary "<concise summary + test proof>" \
  --format md --json
```
*(MCP equivalent: `agm_handoff_return_verify` with strict `lowerCamelCase` JSON: `handoffId`, `fromInstanceId`, `toInstanceId`, `toConversationId`, `repoPath`, `planPath`, `specDir`, `verdictPath`, `instructionFile`, `loopRound`, `maxRounds`, `commitSha`, `summary`, `outputFormat`.)*

### 4.3 Immediate Backward-Compatible Fallback (Works TODAY on AGM `v5.275.0`)
If `agm handoff return-verify` is not yet installed on the local `agm` binary, execute this exact 3-command sequence verbatim (NEVER skip!):

```bash
agm orchestrate complete --instance "<executorInstanceId>" --repo "<canonicalRepoPath>" --status ready_for_audit --summary "<summary>" --json
agm orchestrate send \
  --instance "<originInstanceId>" \
  --repo "<canonicalRepoPath>" \
  --conversation "<originConversationId-or-latest>" \
  --dispatch-policy fifo \
  --file "<verificationLedgerPath>" \
  --tag "v10_return_verify_r<loopRound>" \
  --prompt "[V10 RETURN-TO-SENDER VERIFICATION | Round <loopRound>/<maxRounds>] Executor <executorInstanceId> completed execution for Plan <NN> on commit <headSha>. Same Plan: @[<planPath>]. Same Spec: @[<specDir>]. Verification Ledger: @[<verificationLedgerPath>]. Same Goal: @[<instructionFile>]. Independently verify current HEAD against every REQ, wave step, verification gate, 12-Pillar V6 Coding Guidelines, and /learn RCAs. If anything is missing or broken, decide whether to author a delta fix plan and dispatch Round <loopRound+1> back to <executorInstanceId>; if everything is verified with zero gaps, emit GREEN (## Audit Verdict — PASS) and close the loop." \
  --json
agm confirm-running "<verificationLedgerPath>" "<originInstanceId>" -p "<canonicalRepoPath>" --wait-secs 20 --allow-queued --json
```

### 4.4 Unmatched Origin Workspace Guard (`QueuedPending` Handling)
- If `agm confirm-running` or `agm qe status -i <originInstanceId>` reports `state == "QueuedPending"` with `[workspace_window_unmatched]` (e.g., Origin currently has a different project window focused):
  - **DO NOT force-inject** into the wrong project's chat window!
  - **DO NOT cancel** any active prompt on Origin!
  - Report the exact `promptId`, `<originInstanceId>`, `<canonicalRepoPath>`, and 1-line recovery command (`agm qe retry <promptId> --json` once Origin switches back to `<canonicalRepoPath>`) honestly in the Executor's final summary.

---

## Phase 5 (Origin Side — Phase 3 Skeptical Auditor): Independent Verification Protocol & Autonomous Delta-Plan Loop

> **Trigger:** Origin receives `[V10 RETURN-TO-SENDER VERIFICATION | Round <loopRound>/<maxRounds>]` (via `agm handoff return-verify` or `agm orchestrate send` fallback) pointing to the **SAME Plan, SAME Spec, SAME Goal, Verification Ledger, and `<headSha>`**.
> **Origin Stance:** **SKEPTICAL INDEPENDENT AUDITOR (READ-ONLY ON APPLICATION CODE).** Treat every executor summary claim as an unverified hypothesis until proven directly from current `HEAD` on disk!

### 5.1 Mandatory 7-Step Skeptical Verification Checklist (`V10.3`)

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
     5. If ANY visual defect or actionable UI/UX improvement is observed, record it as `UI-GAP-xx`, **DO NOT emit `GREEN`**, plan the fix in the next Delta Round, and send it back to the same executor instance!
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
6. **Step 6 — How Verification Information Is Sent Back & Cumulative-Context Multi-Round Delta Plan (`2-3+` Rounds):**
   - When ANY `GAP-xx`, `CG-GAP-xx`, or `UI-GAP-xx` exists AND `loopRound < maxRounds` (default `3`, running `2-3+` rounds as needed until `GREEN`), author `05-delta-round-2-goal-instructions.md` (`06-delta-round-3-goal-instructions.md` for Round 3) and send it back to the **SAME `executorInstanceId`** via non-cancelling FIFO + `agm confirm-running`.
   - **Mandatory Cumulative Context Escalation (Every Round Adds MORE Context — NEVER Resend a Vague Prompt!):**
     1. **Cumulative Round Ledger (`Round 1..N`):** Prior commit SHAs, what is now `PASS` (do not regress!), and what remains `FAIL` or newly regressed.
     2. **Exact Code-Assumption & Functional Gaps (`GAP-xx`):** `file:line`, expected behavior vs actual code on `HEAD`, concrete before/after patch spec.
     3. **Exact Coding-Guideline Remediation List (`CG-GAP-xx`):** Every file `>300L` (`.tsx >100L`), function `>15L`, nested `if` / unsimplified `if/else`, invalid boolean, swallowed error, or magic string with exact refactor target (extract helper name, invert guard clause, split file).
     4. **Exact Playwright Visual Observation Notes & UI/UX Improvement Plan (`UI-GAP-xx`, when UI task):** Screenshot path, exact visual/UX defect observed, design-system token/rule violated, and concrete component/CSS fix.
     5. **Same Origin Return-Address Envelope (`loopRound = N+1`):** Same `originInstanceId`, `originConversationId`, `executorInstanceId`, `planPath`, `specDir`, `verificationLedgerPath`, plus Mandatory Return-to-Sender callback so the same executor fixes everything, re-verifies, pushes, and returns back to Origin for the next audit round.
7. **Step 7 — Autonomous Origin Verdict & Loop Decision (`GREEN` vs. `DELTA_PLAN_LOOP` vs. `ESCALATED_MAX_ROUNDS`):**

#### Outcome A — `GREEN` (`PASS`, Zero Gaps, Zero Guideline Violations, Zero UI Defects)
1. Emit a clean **Weighted Markdown Verdict Card** starting with `## Audit Verdict — PASS` (NEVER dump visible raw `<<<LOOP_VERDICT_JSON>>>` blocks!):
   ```markdown
   ## Audit Verdict — PASS

   **GREEN — All requirements, code assumptions, coding guidelines, and Playwright UI checks verified; nothing missing; loop closed.**

   | Version / Round | Commit | Verification Gates | REQs Verified | Guideline Score | UI Check | Known Gaps |
   | :--- | :--- | :--- | :---: | :---: | :---: | :---: |
   | V10 Round `<loopRound>/<maxRounds>` | `<shortSha>` | `V01–VNN PASS` | `NN / NN` | `10/10` | `PASS` / `N/A` | `0` |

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

   <!-- agm:loop-verdict-json {"status":"PASS","decision":"GREEN","loopRound":<loopRound>,"maxRounds":<maxRounds>,"commitSha":"<headSha>","missingCount":0,"gapCount":0,"cgGapCount":0,"uiGapCount":0,"handoffId":"<handoffId>"} -->
   ```
2. Close tracking cleanly (if `handoffId` is active):
   ```bash
   agm handoff complete "<handoffId>" --status passed --summary "GREEN — All requirements verified on <headSha>; zero gaps." --format md --json
   ```
3. Confirm the master plan is archived at `.ai-memory/plans/completed/<nn>-<slug>.md` (and `02-spec/21-app/readme.md` marks `<nn>-<slug>` as `completed`).
4. **END LOOP — STOP cleanly.**

#### Outcome B — `DELTA_PLAN_LOOP` (`CONTINUE`, Functional / Guideline / UI Gaps Found AND `loopRound < maxRounds`)
1. **Explicitly Decide Whether a Delta Plan Is Needed:**
   - Reason explicitly in visible chat over every missing item, code-assumption gap, coding-guideline breach, or Playwright UI/UX issue. Confirm whether an automated bounded follow-up Delta Plan is safe and unambiguous (if a true product ambiguity requires user input, record it in `.ai-memory/ambiguity/new/` and pause for user decision instead of guessing).
2. **Author Cumulative-Context Delta Plan (`Round N+1`):**
   - Author `.ai-memory/plans/pending/<nn>-delta-r<N+1>-<slug>.md` and `02-spec/21-app/<nn>-<slug>/05-delta-round-<N+1>-goal-instructions.md` (use `06-delta-round-3-goal-instructions.md` for Round 3).
   - Include: **Cumulative Round Ledger (`Round 1..N`)**, exact `GAP-xx` (code/assumption), exact `CG-GAP-xx` (file size, function size, nested `if` / `if/else`, booleans, errors, enums), exact `UI-GAP-xx` (Playwright screenshot paths, visual notes, UI/UX improvement spec), atomic fix steps (`D001..D_K`), exact re-verification gates, full 12-Pillar + Stack Override rules, Mandatory Return-to-Sender Final Gate, AND the **EXACT SAME Origin Return-Address Metadata Block** with `loopRound: <loopRound + 1>`, `maxRounds: <maxRounds>`, and updated `instructionFile`.
3. **Emit Weighted Markdown `CONTINUE` Card + Dispatch Non-Cancelling FIFO Back to the SAME `executorInstanceId`:**
   ```markdown
   ## Audit Verdict — CONTINUE

   **DELTA_PLAN_LOOP — `<K>` concrete gap(s) detected on `<shortSha>` (`GAP`: `<g>`, `CG-GAP`: `<c>`, `UI-GAP`: `<u>`); dispatching cumulative Delta Plan Round `<loopRound+1>/<maxRounds>` back to `<executorInstanceId>`.**

   | Round | Commit | Gaps Found | Guideline Score | UI Check | Delta Plan File | Next Action |
   | :--- | :--- | :---: | :---: | :---: | :--- | :--- |
   | `Round <loopRound>/<maxRounds>` | `<shortSha>` | `<K>` | `<score>/10` | `FAIL` / `PASS` / `N/A` | `02-spec/21-app/<nn>-<slug>/05-delta-round-<N+1>-goal-instructions.md` | Dispatch FIFO -> Same Executor -> Await Return |

   ### Cumulative Round Ledger (`Round 1..N`)
   - `Round <r>` (`<sha>`): Resolved `[...]` | Remaining / New `[...]`

   ### Coding Guideline Compliance Audit
   | Check | Status | Violations (`file:line`) |
   | :--- | :---: | :--- |
   | File caps (`<=300L`, `.tsx <=100L`) & Function caps (`<=15L`) | `FAIL`/`PASS` | `<rel-path>:<line> (<N>L)` |
   | Zero nested `if`s, simplified `if/else` & positive `is*`/`has*` booleans | `FAIL`/`PASS` | `<rel-path>:<line>` |
   | Error sovereignty, enums/`byteenum`, SQL repo, LF, paths, secrets | `FAIL`/`PASS` | `<rel-path>:<line>` |

   ### UI/UX Visual Verification Notes (Playwright)
   - `<route> @ <viewport> (<theme>)`: screenshot `<rel-path.png>` inspected via `read_file` -> `<exact observed defect or improvement>`

   ### Exact `file:line` Gaps Requiring Remediation
   - `GAP-01`: `<rel-path>:<line>` — `<code assumption / functional defect>` -> `<exact fix>`
   - `CG-GAP-01`: `<rel-path>:<line>` — `<guideline violation>` -> `<exact refactor target>`
   - `UI-GAP-01`: `<rel-path>:<line>` — `<Playwright observation>` -> `<exact UI/UX fix>`

   <!-- agm:loop-verdict-json {"status":"CONTINUE","decision":"DELTA_PLAN_LOOP","loopRound":<loopRound>,"nextRound":<loopRound+1>,"maxRounds":<maxRounds>,"commitSha":"<headSha>","gapCount":<K>,"cgGapCount":<c>,"uiGapCount":<u>,"deltaInstructionFile":"02-spec/21-app/<nn>-<slug>/05-delta-round-<N+1>-goal-instructions.md","handoffId":"<handoffId>"} -->
   ```
   - Run `--dry-run` first, then dispatch `05-delta-round-<N+1>-goal-instructions.md` to `<executorInstanceId>` using canonical `<canonicalRepoPath>` and non-cancelling FIFO (`agm handoff send` / `agm orchestrate send` / `agm loop plan-run`).
   - Run mandatory live pickup confirmation:
     ```bash
     agm confirm-running \
       02-spec/21-app/<nn>-<slug>/05-delta-round-<N+1>-goal-instructions.md \
       <executorInstanceId> \
       -p "<canonicalRepoPath>" \
       --wait-secs 30 \
       --allow-queued \
       --json
     ```
   - **STOP & YIELD in Origin** until Executor completes Round `<loopRound + 1>` and returns verification again!

#### Outcome C — `ESCALATED_MAX_ROUNDS` (`FAIL`, Remaining Gaps AND `loopRound >= maxRounds`)
1. **Hard Anti-Infinite-Loop Stop:** NEVER dispatch Round `maxRounds + 1`!
2. Emit Weighted Markdown `## Audit Verdict — FAIL` card:
   ```markdown
   ## Audit Verdict — FAIL

   **ESCALATED_MAX_ROUNDS — Hard cap (`<maxRounds>` rounds) reached with `<K>` unresolved gap(s); human review required.**

   > **Caveats (`<K>`):** Loop stopped cleanly to prevent infinite bounce-back. Exact unresolved defects on `<shortSha>` are listed below for human decision.

   ### Unresolved Gaps After Round `<loopRound>/<maxRounds>`
   - `GAP-01`: `<rel-path>:<line>` — `<exact remaining defect and why prior round did not resolve it>`

   <!-- agm:loop-verdict-json {"status":"FAIL","decision":"ESCALATED_MAX_ROUNDS","loopRound":<loopRound>,"maxRounds":<maxRounds>,"commitSha":"<headSha>","gapCount":<K>,"handoffId":"<handoffId>"} -->
   ```
3. Close tracking as failed (if `handoffId` is active):
   ```bash
   agm handoff complete "<handoffId>" --status failed --summary "ESCALATED_MAX_ROUNDS after <maxRounds> rounds on <headSha>; <K> unresolved gaps." --format md --json
   ```
4. **STOP for human intervention.**

---

## Phase 6: Origin Handoff Report & Immediate Yield (After Round 1 or Delta Dispatch)

Once the spec packet, master plan (or delta plan), subtasks, `/goal` instruction with Origin Return-Address Envelope, validations, AGM dispatch, and `agm confirm-running` check are complete, **STOP IMMEDIATELY IN ORIGIN** (do NOT poll in a loop and do NOT start coding in Origin) and output:

```markdown
### ✅ Origin V10 Closed-Loop Plan & AGM Handoff Summary

| Field | Value |
| :--- | :--- |
| **Origin Planner / Verifier Instance** | `<originInstanceId>` (`<originSeqNum>`, chat `<originConversationId>`) — Planning & Verification ONLY |
| **Target Executor Instance** | `<executorInstanceId>` |
| **Loop Round / Cap** | `Round <loopRound> / <maxRounds>` |
| **Dispatch Mode** | `<Full /goal FIFO | Compact /goal | Compact-Combine | Plan-Loop | Delta Round N+1>` |
| **Prompt / Run / Handoff ID** | `<promptId / runId / handoffId>` |
| **`agm confirm-running` State** | `<RunningConfirmed | QueuedPending | Completed | Blocker>` (`exit <code>`) |
| **Return-to-Sender Contract** | Stamped (`originInstanceId`, `originConversationId`, canonical `originRepoPath`, `planPath`, `specDir`, `verificationLedgerPath`) — Awaiting Executor Return |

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

## 5. Final Non-Negotiable Self-Audit (Origin Dispatch, Executor Return & Origin Verdict Gates)

- [ ] **Top-Instruction Priority Honored:** Every directive, target instance, `maxRounds` override, compact flag, and constraint above this prompt was obeyed verbatim.
- [ ] **800-Step Dual-Phase & 8-Check `PLAN_COMPLETE_GATE` Passed:** Phase 1 (`P001–P400`, effort-proportional) completed 100% locally in Origin; Phase 2 (`E001–E400`, effort-proportional, zero filler) is atomic for low-tier models; all 8 `PLAN_COMPLETE_GATE` checks (mapping, 4-part RCAs, staged `assets/`, linters, Gap Analysis `P350–P400`, stamped Origin Return-Address Envelope, `--dry-run`, user-approval hold if requested) passed BEFORE any live dispatch.
- [ ] **Origin Return-Address Metadata Stamped (`RCA 902`):** `originInstanceId`, `originSeqNum`, `originConversationId`, canonical `originRepoPath` (`git rev-parse --show-toplevel`, NEVER bare `.` on live dispatch), `executorInstanceId`, `planPath`, `specDir`, `verificationLedgerPath`, `instructionFile`, `handoffId`, `loopRound`, and `maxRounds` are stamped verbatim in the `/goal` and every Delta instruction.
- [ ] **Zero App Code Executed in Origin:** Origin authored specs, plans, delta plans, subtasks, and `/goal` instructions (and later ran read-only Phase 3 verification) ONLY — zero edits to application source code, zero unrelated dirty files touched.
- [ ] **3-Stage `/learn` Loop Executed:** Read `.ai-memory/strictly-avoid.md`, `.ai-memory/avoid/`, past RCAs (`.ai-memory/rca/`, `02-spec/22-app-issues/`), and `agm loop history-intel`; embedded concrete never-repeat guardrails and outbound `/learn` persistence rules into every dispatched instruction.
- [ ] **Zero Coding Guideline Reduction (Stack-Adaptive):** All 12 Pillars of V6 Coding Guidelines + target-repo Stack Overrides (`Antigravity-Manager` Rust/TS `agm test`/`agm bump`/`agm deploy`, `gitmap` Go, `bug-reporting-api` PHP), `R1`–`R16`, and explicit `What to Follow / What NOT to Follow` checklists are intact in every dispatched instruction.
- [ ] **Mandatory Subagents Used (`A = 3`):** Discovery (`research`) and disjoint Spec/Plan authoring (`self`) used real `invoke_subagent` calls with zero file overlap and zero worker git commands.
- [ ] **Mandatory Executor Return-to-Sender Contract Embedded & Enforced:** Primary `agm handoff return-verify` (`agm_handoff_return_verify`) + immediate `v5.275.0` fallback (`agm orchestrate complete` + `agm orchestrate send` FIFO + `agm confirm-running`) + unmatched-workspace guard are embedded; Executor NEVER silently stops!
- [ ] **Origin Phase 3 Skeptical Verification & Bounded Delta-Plan Loop Enforced (`v10.3.0`):** On return, Origin pulls `HEAD`, reads actual code against task assumptions (`GAP-xx`), opens UI-based tasks in Playwright to inspect rendered `.png` screenshots via `read_file` and writes `UI/UX Visual Verification Notes` (`UI-GAP-xx`), emits the `Coding Guideline Compliance Audit` table (`<=300L` files / `.tsx <=100L`, `<=15L` funcs, zero nested `if`s, simplified `if/else`, positive `is*`/`has*` booleans, error sovereignty — `CG-GAP-xx`), sends cumulative-context Delta Plans back to the **same executor instance** across 2–3+ rounds (`loopRound < maxRounds`), emits Weighted Markdown `## Audit Verdict — PASS|CONTINUE|FAIL` + hidden `<!-- agm:loop-verdict-json ... -->`, archives on `GREEN`, and escalates `ESCALATED_MAX_ROUNDS` cleanly at `maxRounds`.
- [ ] **SSOT-First, AGM Safety & Path/LF/Secret Hygiene Verified:** V10 edited in `gitmap` Root SSOT first; `--dry-run` + non-cancelling FIFO + `agm confirm-running` verified; strictly repo-relative paths in repo files (zero drive letters or file-URI schemes), pure UNIX LF (`\n`), lowercase filenames, and zero secrets anywhere.

---

## 6. V10.1 Precision, Strict `RCA` 4+1, Folder Separation & Design Glow Rules (`Spec 593`)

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
- Require `02-verification.md` (`V01..VNN` real command outputs) + Playwright PNG visual inspection via `read_file` before release, and close only after Origin acknowledges Return-to-Sender.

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
   - **TOTAL BAN on Quick/Early Stopping:** Do NOT terminate, emit a completion summary, or stop looping while ANY weighted `Task-01..Task-NN`, spec requirement, verification gate `V01..VNN`, or Return-to-Sender check remains incomplete or unverified. Self-loop continuously through all allocated steps (`P001..P400`, `E001..E400`, and bounded `Delta Plan Round N+1` up to `maxRounds`).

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

Before concluding execution (or Phase 3 Origin `GREEN` verdict), render ALL four tables vertically (one bullet/row per weighted `Task-01..Task-NN`; TOTAL BAN on horizontal run-on task concatenation):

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
| **V10 Return-to-Sender** | Returned to `originInstanceId` + `agm confirm-running` | `✅ VERIFIED` | `handoffId` / `promptId` |

### Masked Verification Script (Zero Plaintext Secrets)
```bash
gitmap status --dirty --compact
gitmap user info
gitmap heatmap status --task "<task-slug>"
gitmap aum search "file:///" <folder> -e <ext>
gitmap aum search "C:\\" <folder> -e <ext>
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
- [ ] Mandatory V10 Return-to-Sender executed back to `originInstanceId` with `agm confirm-running` proof.

---

## MUST FOLLOW NON-NEGOTIABLE

Listen, past runs of these turns have been sloppy and stupid as fuck: wrong step counts, partial task lists dumped into chat instead of files, plans and session summaries half-filled with "[N]" placeholders, folders skimmed, open ambiguities ignored, CI/CD issues and `plans/subtasks/` forgotten, user commands dropped, coding guidelines bypassed, detailed specs chopped and summarized into useless junk, uppercase readme.md files left uncorrected, `.ai-memory/learned/` created by accident, `strictly-avoid.md` overwritten, and explicit user instructions softened after being told not to. WTF. How on earth are you reverting to this carelessness, are you stupid?? Stop doing that, you stupid fuck. Read the whole codebase, read every folder in `02-spec/` and `.ai-memory/`, confirm root `readme.md` is strictly lowercase, find the root cause in one sentence, capture commands, issues, and pending tasks without omitting a single item, write the spec files and memory files in the right paths, update every index in the same turn, sync `readme.md` with `what-to-read.md`, preserve detailed specs verbatim with zero truncation, group commits with clear messages, and push everything to git before ending. Going deep IS the job. If you are not going deep, you are not doing the job. Violating this is auto-reject on the same tier as RULE 0. Avoid stupidity and being careless, you stupid fuck. Where is your attention, are you stupid? Tell me. Your stupidity is going on top of my head. Where did you learn this stupidity? If I could find you, I could slap you.
