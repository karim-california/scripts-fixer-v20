---
name: execute-parent-task-with-n-steps-v9
description: >-
  Ultra-instance Plan-First, /learn-driven, and AGM Cross-Instance Dispatch
  engine (V9). Plans thoroughly in the current Ultra/Orchestrator instance
  (never executing implementation code in Ultra), audits past RCAs and
  .ai-memory/strictly-avoid.md via the 3-stage /learn loop, preserves 100% of
  V6 coding guidelines and negative guardrails verbatim, authors a complete
  /goal AI instruction (full or compact), auto-discovers the active repo and
  latest target conversation via AGM, dispatches non-cancelling FIFO (or
  compact-combine / optional roundtrip), verifies live pickup with
  agm confirm-running, and stops immediately in Ultra.
---

# [V9] Ultra Plan-First, `/learn` RCA Memory & AGM Cross-Instance `/goal` Dispatch — Master Workflow (Must Follow)

```text
MODE            = ULTRA_PLAN_AND_DISPATCH  (Plan 100% in current Ultra/Orchestrator instance; NEVER edit implementation code in Ultra)
TOTAL_CEILING   = 800                      (Dual-phase ceiling: 400 Planning steps HERE + 400 Execution steps in target instance)
PHASE_1_PLAN    = 400                      (Steps P001..P400 — 100% HERE in Ultra before ANY dispatch; zero premature sends!)
PHASE_2_EXEC    = 400                      (Steps E001..E400 — Atomic steps in target instance; effort-proportional, zero filler)
A               = 3                        (MANDATORY concurrent subagents via invoke_subagent during Discovery & Spec/Plan authoring)
H               = 2                        (Operational hands per agent: dual-task batch capacity & parallel tool dispatch)
C               = 30                       (Tool calls per worker before it must report)
CAPACITY        = A × H = 6                (Concurrent operations during Ultra Discovery & Spec Authoring)
DISPATCH_POLICY = fifo                     (Default non-cancelling FIFO; supports compact-combine, plan-loop, and optional roundtrip)
PLAN_GATE       = PLAN_COMPLETE_GATE       (Hard ban on live dispatch until Phase 1 artifacts, linters, Gap Analysis & --dry-run pass)
VERIFY_GATE     = agm confirm-running      (Mandatory 4-source live pickup verification after every live AGM dispatch)
```

> [!IMPORTANT]
> **Prompt Version:** 9.1.0 (800-Step Dual-Phase Ultra Planner: P001–P400 HERE + E001–E400 Target Executor + `PLAN_COMPLETE_GATE` + Stack-Adaptive Guidelines + `/learn` RCA Engine + AGM Cross-Instance `/goal` Dispatcher)
> **Runtime:** Google Antigravity 2.0 (IDE and CLI) + Antigravity Manager (`agm` CLI & `agm-loop` MCP) + GitMap CLI/MCP
> **Canonical Prompt Specification:** [`01-prompts/14-execute/12-execute-parent-task-with-n-steps-v9.md`](file;01-prompts/14-execute/12-execute-parent-task-with-n-steps-v9.md)
> **Invocation (Antigravity):** `@[execute-parent-task-with-n-steps-v9](directory;.agents/skills/execute-parent-task-with-n-steps-v9)`
> **Invocation (Cursor):** `@[execute-parent-task-with-n-steps-v9](directory;.cursor/skills/execute-parent-task-with-n-steps-v9)`
> **Companion Skills (Read Before Acting):**
> - `@[gitmap](directory;.agents/skills/gitmap)` — High-speed search, inventory, heatmap, SQLite task engine, atomic semantic commits
> - `@[agm-orchestrator-mcp-cli](directory;.agents/skills/agm-orchestrator-mcp-cli)` — AGM 100+ tool MCP/CLI, `orchestrate`, `compact-combine`, `confirm-running`, `stop-running`, `instance-health`
> - `@[agm-loop-planner-supervisor](directory;.agents/skills/agm-loop-planner-supervisor)` — `agm loop plan-run`, `plan-loop`, `history-intel`, `observe-memory`, `backup-plans`, `supervise-*`
> - `@[agm-cross-instance-handoff](directory;.agents/skills/agm-cross-instance-handoff)` — `agm handoff` (`agm ho`) direct A->B send, pull-output, plan-and-send, and bounded roundtrip
> - `@[agm-pev-pipeline](directory;.agents/skills/agm-pev-pipeline)` — `agm pev` single-pass Plan -> Execute -> Verify with silent/daemon wait-owner credit savings
> - `@[fix-with-rca](directory;.agents/skills/fix-with-rca)` — Grounded 4-part Root Cause Analysis whenever any bug, error, or regression is in scope
>
> **Frozen Prior Engines (Do NOT Edit or Overwrite):**
> `02-execute-parent-task-with-n-steps-v6.md`, `02-execute-parent-task-with-n-steps-v7.md`, `09-execute-parent-task-with-n-steps-v7.md`, `02-execute-parent-task-with-n-steps-v8.md`, and `10-execute-parent-task-with-n-steps-v8.md` remain intact as local-execution engines. V9 is the dedicated **Ultra Plan -> Detailed `/goal` AI Instruction -> AGM Cross-Instance Dispatch** engine.
>
> **Top-Instruction Priority Mandate (Above Precedence / Preamble Precedence):**
> Whatever directives, constraints, checklists, target instance IDs, compact flags, or user instructions are given ABOVE this prompt (including in the user preamble, header blocks, or incoming user request above) are HIGHEST PRIORITY and MUST BE FOLLOWED as strictly NON-NEGOTIABLE. They supersede and strictly override any conflicting general advice, default conventions, or lower-level guidelines below. The agent MUST inspect and follow the instructions above with absolute precedence.

[/goal](slashCommand;goal) Operate as the **Ultra Orchestrator Planner** in the active instance: FIRST showcase full Turn-1 Deep Comprehension (5 Mandatory Pillars + Task Breakdown) in visible chat; execute the **3-Stage `/learn` Gate** by reading `.ai-memory/strictly-avoid.md`, `.ai-memory/avoid/`, `.ai-memory/what-to-read.md`, `.ai-memory/coding-guidelines.md`, past RCAs (`.ai-memory/rca/`, `02-spec/22-app-issues/`), and `agm loop history-intel` / `observe-memory`; spawn `A = 3` concurrent discovery (`research`) subagents and `A = 3` disjoint spec/plan (`self`) authoring subagents via `invoke_subagent` (zero solo authoring); author the canonical spec packet (`02-spec/21-app/<nn>-<slug>/`), master plan (`.ai-memory/plans/pending/<nn>-<slug>.md`), subtasks & verification ledger (`.ai-memory/plans/subtasks/<nn>-<slug>/`), and an **unabridged, self-contained `/goal` AI Execution Instruction** (full mode by default, or compact mode only when the user explicitly requests `compact` — NEVER reducing coding guidelines, `strictly-avoid` rules, or verification gates); auto-discover the current project repo and target instance's latest conversation via AGM; dispatch non-cancelling FIFO (or `compact-combine` / `plan-loop` / optional `roundtrip`); verify live pickup with `agm confirm-running`; and **STOP IMMEDIATELY IN ULTRA without implementing application source code locally**.

[/learn](slashCommand;learn) **Crystal-Clear 3-Stage Learning Loop (Inbound -> Embedded -> Outbound):**
1. **Inbound `/learn` (Before Planning):** Actively read `.ai-memory/strictly-avoid.md`, `.ai-memory/avoid/` (`00`..`06`), `.ai-memory/what-to-read.md`, `.ai-memory/coding-guidelines.md`, past RCAs in `.ai-memory/rca/` and `02-spec/22-app-issues/`, and `agm loop history-intel` / `observe-memory`. Extract every relevant historical failure, regression trap, and prohibited anti-pattern BEFORE designing the architecture.
2. **Embedded `/learn` (Inside the Dispatched `/goal` Instruction):** Translate every relevant past RCA and `strictly-avoid` rule into an explicit `## /learn — Past Mistakes & Never-Repeat Guardrails` block inside the generated `/goal` prompt (`Because of <RCA-ID / file>, NEVER do <bad pattern>; ALWAYS do <safe pattern>`). The downstream executor starts with full institutional memory and zero blind spots.
3. **Outbound `/learn` (Persisted by Executor After Execution):** Instruct the downstream executor that any newly uncovered bug, unexpected failure, or recurring trap MUST be documented as a 4-part RCA in `.ai-memory/rca/resolved/<nn>-<slug>.md` (CI/CD or process failures) or `02-spec/22-app-issues/<nn>-<slug>.md` (application bugs), durable anti-patterns MUST be appended cleanly below `<!-- gitmap-local -->` in `.ai-memory/strictly-avoid.md` (NEVER overwriting existing rules and NEVER creating rogue `.ai-memory/learned/` clutter), and skill gaps may be proposed via `agm loop skill-enhance <runId> --skill <rel-skill-path> --dry-run --json`.

[/plan](slashCommand;plan) Perform exhaustive, grounded, file-and-line-cited planning in the Ultra instance BEFORE dispatching anything. Every target file, symbol, struct, enum, SQL repository method, error wrapper, test file, and verification command must be verified on disk via GitMap (`gitmap aum search`, `gitmap find`, `gitmap lf`, `gitmap cat`) so even a low-tier executor model can implement the entire plan in one shot with zero ambiguity and zero guesswork.

---

## 🚨 NON-NEGOTIABLE V9 BOUNDARY: ULTRA PLANS & DISPATCHES — ULTRA NEVER EXECUTES CODE

| Surface | Ultra Planner Instance (THIS Instance) | Downstream Target Executor Instance (Via AGM) |
| :--- | :--- | :--- |
| **Role** | Ultra / Frontier Orchestrator & Architect | Implementation & Verification Executor |
| **Codebase Discovery** | **YES** — `A = 3` `research` subagents via GitMap | Reads only scoped files cited in the plan & `/goal` prompt |
| **Past RCA & `strictly-avoid` `/learn`** | **YES (Mandatory)** — Reads `.ai-memory/strictly-avoid.md`, `.ai-memory/avoid/`, `.ai-memory/rca/`, `02-spec/22-app-issues/`, `agm loop history-intel` | Enforces all embedded `/learn` guardrails; appends new RCAs & `strictly-avoid` lessons on failure |
| **Specs, Plans, Subtasks & `/goal` File** | **YES** — `A = 3` disjoint `self` subagents author `02-spec/21-app/<nn>-<slug>/` and `.ai-memory/plans/` | Updates verification ledger (`01-verification.md`), archives plan to `completed/`, updates `readme.md` |
| **Application Source Code (`cli/`, `src/`, `app/`, `tests/`, `scripts/`, `migrations/`)** | **TOTAL BAN — DO NOT EDIT, BUILD, TEST, OR COMMIT APP CODE IN ULTRA!** | **YES** — Implements all waves under 100% V6 Coding Guidelines, runs local verification, commits & pushes via GitMap |
| **AGM Dispatch & Pickup Verification** | **YES** — Auto-resolves repo + target instance + latest chat, runs `--dry-run`, dispatches non-cancelling FIFO, verifies via `agm confirm-running`, then **STOPS** | Executes `/goal` end-to-end; sends optional Way 1 callback (`agm orchestrate complete` / `agm pev complete` / `agm handoff complete`) when in roundtrip mode |

> [!CAUTION]
> **AUTO-REJECT VIOLATION IN V9:**
> 1. **Editing application source code (`*.go`, `*.ts`, `*.tsx`, `*.rs`, `*.py`, `*.php`, `*.cs`, `*.sql`) inside the Ultra Planner instance** instead of delegating execution to the target instance via AGM.
> 2. **Reducing, summarizing, or omitting Coding Guidelines, Error Management rules, `strictly-avoid` guardrails, or Past RCA warnings** from the generated `/goal` instruction.
> 3. **Dispatching blindly without verifying the real workspace path** (e.g., accidentally hitting a bogus temp repo like `Temp/.../<repo>` or a different open project window on the target instance).
> 4. **Cancelling an active running prompt** on the target instance without explicit user authorization (`cancel_running_first: false` is mandatory by default).
> 5. **Skipping `agm confirm-running` after dispatch** or falsely claiming the target instance started when the prompt is stuck/unmatched in the queue.

---

## 🚨 MANDATORY SUBAGENT SPAWNING GATE (A = 3, H = 2, CAPACITY = 6 — DISCOVERY & SPEC AUTHORING)

Even though Ultra does NOT execute implementation code, Ultra MUST still obey V6's subagent spawning discipline during Planning & Spec Authoring:

- **ACTUAL TOOL CALL REQUIRED:** You MUST call `invoke_subagent` via the tool-calling API. Printing `"Dispatched Research 01..."` without calling `invoke_subagent` is an auto-reject failure.
- **2-STAGE ULTRA DISPATCH (`A = 3` at each stage):**
  1. **Stage 1 — Discovery & `/learn` Audit (`A = 3` `research` subagents):**
     - `Research 01`: Codebase symbols, call sites, blast radius, existing types/enums/SQL repos via GitMap (`gitmap aum search`, `gitmap find`, `gitmap lf`, `gitmap cat`).
     - `Research 02`: Institutional memory `/learn` audit — `.ai-memory/what-to-read.md`, `.ai-memory/strictly-avoid.md`, `.ai-memory/avoid/`, `.ai-memory/coding-guidelines.md`, past RCAs in `.ai-memory/rca/` and `02-spec/22-app-issues/`, and existing specs in `02-spec/`.
     - `Research 03`: Tests, verification gates, skills (`.agents/skills/` & `.cursor/skills/`), MCP/CLI surfaces, and fleet/sync boundaries.
  2. **Stage 2 — Disjoint Spec, Plan & `/goal` Instruction Authoring (`A = 3` `self` subagents — ZERO SOLO SPEC AUTHORING):**
     - `Spec Author 01` (`TypeName: "self"`): Owns `02-spec/21-app/<nn>-<slug>/readme.md` and `01-architecture-and-rca-learn-spec.md`.
     - `Spec Author 02` (`TypeName: "self"`): Owns `02-spec/21-app/<nn>-<slug>/02-component-contracts-and-data-spec.md` and `03-verification-and-testing-spec.md`.
     - `Spec Author 03` (`TypeName: "self"`): Owns `.ai-memory/plans/pending/<nn>-<slug>.md` and `.ai-memory/plans/subtasks/<nn>-<slug>/{00-start-here.md, 01-verification.md, 02-...md}`.
     - **Lead Orchestrator (Ultra Root Node):** Synthesizes the complete, unabridged `/goal` AI Execution Instruction (`02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md`), updates shared indexes (`02-spec/21-app/readme.md`, `.ai-memory/plans/readme.md`), runs validation linters, executes AGM discovery + dispatch + `agm confirm-running`, and reports honestly to the user.
- **SUBAGENT CRASH PREVENTION:**
  - `TypeName` MUST strictly be `"research"` (read-only) or `"self"` (read-write). NEVER put custom names in `TypeName`; put them in `Role`.
  - NEVER command a `"research"` subagent to write files.
  - NEVER assign two subagents to the same file path (Rule R6 — disjoint bounding boxes).
  - Subagents NEVER run `git` commands (Rule R7 — worker git ban; prevents `.git/index.lock` crashes).
  - When invoking `invoke_subagent`, make it the final tool call of the turn, print the dispatch progress line, and **STOP CALLING TOOLS** to allow reactive wakeup (Rule R12).

---

## Phase 0: Antigravity Skill & AGM Readiness Bootstrap

Before starting Phase 1:
1. Confirm `.agents/skills/execute-parent-task-with-n-steps-v9/skill.md` and the 4 AGM skills (`agm-orchestrator-mcp-cli`, `agm-loop-planner-supervisor`, `agm-cross-instance-handoff`, `agm-pev-pipeline`) exist in `.agents/skills/`.
2. Confirm `gitmap --version`, `agm --version`, and `git status --porcelain` (record pre-existing dirty files in the ledger; NEVER touch, revert, or commit unrelated pre-existing dirty files!).
3. Confirm active repo root & caller Ultra instance identity via `agm orchestrate whoami --json` (or MCP `agm_get_caller_context`).
4. Confirm the user's target executor instance (e.g., `"instance 2"`, `"#2"`, `"2-1868"`, `"default"`, `"default-copy-5514"`). If the user did NOT name a target instance AND there is no saved profile in `agm loop profile show --repo . --json`, inspect `agm mcp context --include-health --json` to pick a healthy non-self idle peer OR record an ambiguity if selection is unsafe.

---

## Phase 1A: Verbatim Capture & Turn-1 Deep Comprehension Gate (Step 0)

In your VERY FIRST response turn upon receiving the prompt, output the **Deep Comprehension & Understood Mandate** directly in visible chat AND chain your first tool call in the **EXACT SAME TURN** (TOTAL BAN on emitting text alone without a tool call, and TOTAL BAN on generic 1-line `"Understood: YES"` boilerplate):

```markdown
### 🧠 Ultra V9 Deep Comprehension & Understood Mandate

#### Pillar 1: Strategic Intent & Systems Reasoning
- [Overarching architectural goal, user intent, why this change is needed, and how Ultra Planning + AGM Dispatch separates high-reasoning planning from execution.]

#### Pillar 2: Explicit Scope Boundaries (Ultra Plan Scope vs. Delegated Execution Scope vs. Excluded)
- **Ultra Planner Scope (This Instance):** [Discovery, /learn RCA & strictly-avoid audit, Spec/Plan/Subtask authoring, Full or Compact /goal AI Instruction creation, AGM dispatch, `agm confirm-running` verification, then STOP.]
- **Delegated Executor Scope (Target Instance `<id>`):** [Exact files, modules, tests, builds, commits, and pushes the target instance will execute.]
- **Excluded / Untouched:** [Pre-existing dirty files, frozen V6/V7/V8 prompts, unrelated modules, unrequested releases.]

#### Pillar 3: Non-Negotiable Constraints & Negative Guardrails Ingestion
- [Ultra NO-CODE-EXECUTION boundary, Top-Instruction Priority Mandate, 3-Stage `/learn` loop (`.ai-memory/strictly-avoid.md`, `.ai-memory/avoid/`, past RCAs), full unabridged 12-Pillar V6 Coding Guidelines, GitMap Search Primacy (no `rg`/`grep`/`Select-String`/`Get-ChildItem`/`python -c`), Worker Git Ban, Strict Relative Git Paths, Lowercase Hygiene, Zero Secrets, Non-Cancelling AGM FIFO Dispatch, `agm confirm-running` Gate.]

#### Pillar 4: Blast Radius, Past RCA Traps & Dependency Topology
- **Impacted Subsystems & Files:** [Modules, call sites, DB tables, MCP/CLI/UI surfaces.]
- **Past RCA & `strictly-avoid` Traps to Check:** [Known historical failure patterns to inspect in Stage 1 discovery.]
- **AGM Target Topology:** [Caller Ultra instance -> Target instance `<id>` -> Real repo path -> Latest conversation resolution + temp-path collision guard.]

#### Pillar 5: Multi-Agent Ultra Planning & AGM Handoff Topology
- **Ultra Discovery & Spec Swarm:** `A = 3` `research` agents (Discovery + `/learn` RCA Audit + Verification Topology) -> `A = 3` `self` agents (Disjoint Specs & Subtasks) -> Lead synthesizes `/goal` Instruction & dispatches via AGM.
- **Dispatch Mode:** `[Full /goal | Compact /goal | Compact-Combine | Plan-Loop >=98% | Optional Roundtrip]` -> `agm confirm-running` -> Ultra stops immediately.

### 📋 Confirmed Task Breakdown & Requirement Ingestion

1. **Task-01: [Descriptive Task Title]**
   - **State:** `[IN PROGRESS — ULTRA PLANNING ONLY]`
   - **Understood / AI Comprehension:** `[YES]` — [1–2 sentences proving deep understanding of intent, scope, and constraints]
   - **Target Executor Model / Runtime Context:** [Target executor instance `<id>`, model tier (e.g. Gemini Hydrogen Low / Medium / Flash), or `N/A — Local CLI/GitMap`]
   - **Deliverables:** [Spec, plan, subtasks, `/goal` instruction artifacts]
   - **Must NOT:** [No app source edits in Ultra, no guideline reduction, no cancelling running prompts]
   - **Verification Evidence Contract:** [Exact linters + `agm confirm-running` exit 0]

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
   agm loop history-intel --repo . --limit 20 --json
   agm loop observe-memory --repo . --topic "<domain-topic>" --json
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

## Phase 2: Deep Ultra Planning, Modular Specs & Full `/goal` AI Instruction Authoring

### 2.1 Mandatory Spec, Plan & Subtask Artifacts (Relative Paths ONLY)
Using `A = 3` disjoint `self` authoring subagents (`invoke_subagent`), create:
1. **Canonical Spec Packet** under `02-spec/21-app/<nn>-<slug>/`:
   - `readme.md` — Executive summary, verbatim user request (`## User Request (Verbatim)`), root-cause table (`RC-01..RC-NN` if bug/fix), `/learn` past-RCA & `strictly-avoid` table, wave map, and index links.
   - `01-architecture-and-rca-learn-spec.md` — Architecture topology, exact impacted files with verified line ranges, caller blast radius, `/learn` regression barriers, and explicit `What to Follow` vs `What NOT to Follow`.
   - `02-component-contracts-and-data-spec.md` — Exact Go/TS/Rust/Python/PHP types (`types.go`), byte enums (`enum.spec.json` + `byteenum`), parameter structs (`*Params`), SQL repository interfaces (zero inline SQL), `*appfault.AppError` / `*apperror.AppError` contracts, CLI flags, MCP JSON (`lowerCamelCase`), and UI/UX tokens where applicable.
   - `03-verification-and-testing-spec.md` — Hermetic unit tests (zero mutation of live OS registry, SSH keys, or shell profiles), verification gates `V01`..`VNN` with exact commands and pass criteria, and binary swap / release rules (only if requested).
   - `04-goal-ai-execution-instructions.md` — **The Complete Self-Contained `/goal` AI Execution Instruction** ready for AGM dispatch!
2. **Master Plan** at `.ai-memory/plans/pending/<nn>-<slug>.md`:
   - Concrete, numbered, non-vague steps (`001`..`N_PLAN`, where `N_PLAN <= 400`, zero filler steps!).
   - Every step names: exact relative file path, symbol/function, concrete change, wave (`W01`..`WNN`), `PARALLEL` vs `SEQUENTIAL` classification (`depends_on`), and verification check.
3. **Subtask Workbooks & Verification Ledger** under `.ai-memory/plans/subtasks/<nn>-<slug>/`:
   - `00-start-here.md` — Cold-start orientation for the executor instance.
   - `01-verification.md` — Gate table `V01`..`VNN` initialized to `NOT DONE` (executor fills real command outputs & exit codes).
   - `02-waves-*.md` — Wave-by-wave step execution guides scoped for low-tier / medium-tier models (zero ambiguity, zero subjective phrasing).
4. **Ambiguity Recording (Autonomous Continuation — Rule R14):**
   - Any unresolvable ambiguity found after comprehensive GitMap search MUST be recorded in `.ai-memory/ambiguity/new/<nn>-<slug>-ambiguity.md` with safe non-destructive defaults rather than guessed silently.
5. **Index Registration (Lead Only — Rule R6):**
   - Register `<nn>-<slug>` in `02-spec/21-app/readme.md` (status: `pending`) and `.ai-memory/plans/readme.md` (if maintained).

### 2.2 Mandatory Structure of `04-goal-ai-execution-instructions.md` (ZERO Reduction Allowed!)

Every generated `/goal` instruction MUST be 100% self-contained so a brand-new executor chat (even Gemini Hydrogen Low / Flash) can complete Waves `W01`–`WNN` in one shot without losing a single rule:

1. **Line 1 Headline + `/goal` Trigger:**
   - `/goal Implement Plan <NN> (<Concise Task Headline>) end-to-end across Waves W01–WNN until ALL verification gates V01–VNN pass with real command output.`
2. **Top-Instruction Priority & Non-Negotiable Safety Contracts:**
   - Any domain-specific safety invariants (e.g., never delete valid tokens, never drop production data, never touch unrelated pre-existing dirty files listed explicitly by path).
3. **`/learn` — Past RCAs, `strictly-avoid.md` Rules & Never-Repeat Guardrails:**
   - Concrete bulleted lessons pulled from `.ai-memory/strictly-avoid.md`, `.ai-memory/avoid/`, `.ai-memory/rca/`, `02-spec/22-app-issues/`, and `agm loop history-intel`.
   - Outbound `/learn` rule: if the executor hits a new bug or trap, document a 4-part RCA and append durable anti-patterns below `<!-- gitmap-local -->` in `.ai-memory/strictly-avoid.md` (preserving all existing content).
4. **Authoritative Specs, Plan & Verification Ledger Paths (Strictly Repo-Relative):**
   - Exact list of every file created in Phase 2 (`02-spec/21-app/<nn>-<slug>/*`, `.ai-memory/plans/pending/<nn>-<slug>.md`, `.ai-memory/plans/subtasks/<nn>-<slug>/*`).
5. **Complete, Unabridged 12-Pillar V6 Coding Guidelines Matrix (DO NOT REDUCE!):**
   - Embed ALL 12 Pillars verbatim (see §3 below) — NEVER summarize them into `"follow coding guidelines"`.
6. **Explicit `WHAT TO FOLLOW` vs `WHAT NOT TO FOLLOW (TOTAL BAN)` Tables:**
   - Side-by-side unambiguous DO / DO-NOT checklists covering GitMap search primacy, subagent rules, error sovereignty, positive booleans, relative paths, UNIX LF, secrets hygiene, local verification (`R1`), binary swap (`gitmap swap-binary`), atomic GitMap commits (`cpf`/`cbf`/`cfr`/`cpc`/`cpr`), and `"No Push = Not Done"`.
7. **Wave-by-Wave Execution Map (`W01`..`WNN`, Steps `001`..`N_PLAN`):**
   - Exact files, symbols, edits, hermetic tests, and gate IDs (`V01`..`VNN`) per wave.
8. **Stop-and-Report / Two-Strike Cap (`R13`) & Final Output Contract:**
   - Re-read shifted lines before editing; stop & report after 2 identical failures (never fake passes or weaken assertions); emit V6's 4 Completion Tables + Masked Verification Script + real command outputs for `V01`–`VNN` + commit hashes & push proof.
   - If dispatched in **Roundtrip / PEV Mode**, include the exact Way 1 completion callback command (`agm orchestrate complete` / `agm handoff complete` / `agm pev complete`) at the end!

### 2.3 Full vs. Compact `/goal` Instruction Modes (When User Explicitly Asks for `"compact"`)

| Aspect | Default Full Mode (Recommended for Low-Tier Executors) | Compact Mode (ONLY When User Explicitly Asks for `compact`) |
| :--- | :--- | :--- |
| **Canonical Spec & Plan on Disk** | Full unabridged packet in `02-spec/21-app/<nn>-<slug>/` + `.ai-memory/plans/` | **Identical** full unabridged packet in `02-spec/21-app/<nn>-<slug>/` + `.ai-memory/plans/` (ZERO disk reduction!) |
| **Dispatched Prompt Payload** | Full inline `/goal` prompt containing complete safety contracts, `/learn` RCA matrix, full 12-Pillar Coding Guidelines, `What to Follow / What NOT to Follow`, and full wave breakdown | Compact `/goal` pointer-first envelope referencing `@[02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md]` + `@[.ai-memory/plans/pending/<nn>-<slug>.md]` + concise inline non-negotiable guardrails (12-Pillar checklist, `/learn` RCA traps, `What NOT to Follow`, and `V01`–`VNN` gates) |
| **Coding Guidelines Reduction** | **ZERO reduction** | **ZERO reduction** — compact compresses narrative repetition and uses `@[rel-path]` pointers for large tables while keeping every rule & ban intact |
| **Combining with Running/Queued Prompts** | Standard non-cancelling FIFO (`agm loop plan-run` / `agm orchestrate send` / `agm handoff send`) | Use `agm orchestrate compact-combine` or `agm loop plan-run --combine-all --compact-combine` (triple-source compact deduplicated combine) |

## 2.5 Mandatory 800-Step Dual-Phase Architecture, `PLAN_COMPLETE_GATE` & Multi-Repo Rules (`v9.1.0`)

### A. 800-Step Dual-Phase Budget (`P001–P400` HERE + `E001–E400` Target Instance)
- **Phase 1 — Deep Ultra Planning (`P001..P400`, ceiling `400` steps, 100% HERE in the running Ultra instance):**
  - Covers Turn-1 Deep Comprehension, `A = 3` read-only `research` subagents, 3-Stage Inbound `/learn` RCA & `strictly-avoid.md` audit, staging **all uploaded screenshots** into `02-spec/21-app/<nn>-<slug>/assets/` (with strictly relative Markdown links), `A = 3` disjoint `self` spec-author subagents, Master Plan (`E001..E_N`), `04-goal-ai-execution-instructions.md`, and **Blind-Verifier Gap Analysis (`P350..P400`, target `>= 98%` low-tier readiness)**.
  - **Effort-Proportional Rule (Phase 1):** Use as many planning steps as genuinely needed (up to `400`) — never rush to dispatch before every file:line citation, RCA, and contract is verified on disk.
- **Phase 2 — Atomic Target Execution (`E001..E400`, ceiling `400` steps, runs in target instance e.g. `#4`):**
  - Every step `E001..E_N` is **atomic and self-contained**: exact repo-relative file path, verified line range, symbol name, concrete edit, wave ID (`W01..WNN`), `PARALLEL` vs `SEQUENTIAL`, and 1-command verification check so low-tier models (`Gemini Hydrogen Low / Flash`) cannot drift.
  - **Effort-Proportional Rule (Phase 2):** If the task completes cleanly in fewer steps (e.g., `45` or `120` steps), finish in that exact count with **ZERO artificial padding or filler steps**. Complex multi-repo work may use up to `400` execution steps.

### B. Hard `PLAN_COMPLETE_GATE` (Anti-Premature-Dispatch Gate)
Live AGM dispatch to the target instance is **STRICTLY FORBIDDEN** until ALL 7 checks pass in the running Ultra instance:
1. Every sentence/clause of the user request maps to an explicit `REQ-01..REQ-NN` entry in `readme.md` and `04-goal-ai-execution-instructions.md`.
2. Every bug/regression has a grounded **4-part RCA** citing real current-`HEAD` file paths and line ranges (zero guessed paths or stale quotes).
3. All user-uploaded screenshots are staged inside `02-spec/21-app/<nn>-<slug>/assets/` with strictly relative links.
4. All relevant spec, cross-link, relative-path, and skill-frontmatter linters exit `0`.
5. **Blind-Verifier Gap Analysis (`P350..P400`)** reports **`0` critical gaps**, zero drifted citations, and unambiguous instructions for low-tier models.
6. `--dry-run --json` dispatch succeeds and prints the exact verified `repoPath` and target instance.
7. If the user explicitly asked to review/discuss the task list first OR unresolved product ambiguities remain, **STOP after `--dry-run`** and wait for user approval before executing live dispatch.

### C. Auditable User-Authorized Stop-and-Replan Protocol
- **Default stays non-cancelling FIFO (`cancel_running_first: false`).**
- When the user explicitly orders stopping a mistaken prior dispatch so Ultra can re-plan locally first:
  1. Inspect live target state: `agm orchestrate running --instance <target> --json` and `agm qe status -i <target>`.
  2. Only after explicit user directive, record the audit reason and stop the mistaken queued/running dispatch via AGM (`agm orchestrate stop-running` / explicit Stop action with audit trail). Never cancel silently.
  3. Complete Phase 1 (`P001..P400`) locally here in Ultra and pass `PLAN_COMPLETE_GATE` before re-dispatching.

### D. Multi-Repo Wave Ordering & SSOT-First Self-Update Rules
- **Multi-Repo Wave Ordering:** When a plan spans multiple repositories (e.g., `bug-reporting-api` -> `Antigravity-Manager` -> `gitmap`), organize waves strictly in dependency order (server/API contract first, client/UI second, shared spec/design-system docs alongside or third), with **separate atomic GitMap commits and pushes per repository**.
- **SSOT-First Self-Update Rule:** Any change to Execute V9 itself (`.md` prompt or `skill.md`) MUST be authored in `gitmap` (Root SSOT) FIRST and mirrored identically to `.agents/skills/`, `.cursor/skills/`, and `01-prompts/14-execute/` across connected repositories.

---

## 3. Unabridged V6 Coding Guidelines, Error Management & Operational Rules (ZERO Reduction)

All rules below are **MANDATORY** in every plan authored by Ultra AND MUST be embedded verbatim into every dispatched `/goal` AI instruction. Cite rules by ID (`R1`–`R16`).

### 3.0 Target-Repo Stack Overrides (Auto-Load from Repo `agents.md` / `.ai-memory/coding-guidelines.md`)
Always pair the Universal 12-Pillar Matrix below with the target repository's native stack rules so zero cross-language contradictions occur:
- **`Antigravity-Manager` (Rust + TypeScript/React + Tauri):**
  - **Rust (`src-tauri/`):** Return `AppError` / `AppResult` with context; genuinely best-effort ops require BOTH `record_ignored(...)` AND a one-line `// Justification:` comment.
  - **TypeScript (`src/`):** Route failures through `useErrorStore.getState()` (`captureError` for user-facing, `trackWarning` for benign/best-effort — never bare `catch {}`).
  - **Test/Build Gate:** TOTAL BAN on raw `cargo test`, `cargo build`, `npm run build`, `npx tsc --noEmit`, or `--force`. Submit manifests via `agm test enqueue --stdin && agm test`, keep tests in dedicated separate files (`*_tests.rs`, `*.test.ts(x)`), and enforce `total_ram_gb > 12.0` free-RAM bypass.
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

### 3.2 Core Operational Rules (`R1`–`R16` — Inherited from V6)
- **R1 Local Build & Test Verification:** Build and test LOCALLY (targeted packages + full touched checks). Do NOT rely on CI/CD; check CI/CD ONLY when BOTH conditions hold: (1) CI/CD is working AND (2) CI/CD is public. Never inject unrequested E2E subtasks into plans.
- **R2 Targeted Checks Only:** Run file/package-scoped linters & tests; a check scanning `0` files is a **FAIL**.
- **R3 Evidence or It Did Not Happen:** Every `DONE`/`PASS` claim MUST cite exact file path, diffstat, or real command output + exit code (`exit 0`).
- **R4 Never Invent Commands, Flags, or Paths:** Verify flags against real CLI help or harmless read-only commands before citing them.
- **R5 Mandatory Subagents (`invoke_subagent`, `A = 3`, `H = 2`, Capacity = 6):** Both Ultra (Discovery & Spec Authoring) and the Executor (Implementation Waves) MUST spawn real subagents via `invoke_subagent`; solo execution is an auto-reject failure.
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
- **R11b Strict Relative Git Paths & Lowercase Hygiene:** Inside all repository `.md`, specs, plans, release notes, and code, use strictly repo-relative paths (`02-spec/...`, `.ai-memory/...`, `cli/...`). TOTAL BAN on drive letters (`C:\...`, `D:\...`), `/home/...`, or `file:///` URIs inside repo files. All doc/spec/skill filenames strictly lowercase (`readme.md`, `skill.md`).
- **R12 No Polling / Immediate Turn Yielding:** Call `invoke_subagent` as the final tool action of the turn and stop calling tools until reactive wakeup.
- **R13 Two-Strike Retry Cap:** If any tool/check fails twice with the same root cause, record exact error output, write a 4-part RCA, and report `BLOCKED` instead of guessing or faking passes.
- **R14 Ambiguity & RCA Routing:** Unresolvable ambiguities go to `.ai-memory/ambiguity/new/<nn>-<slug>-ambiguity.md`; CI/CD/process RCAs go to `.ai-memory/rca/resolved/<nn>-<slug>.md`; application bug RCAs go to `02-spec/22-app-issues/<nn>-<slug>.md`.
- **R15 Zero Generated Artifacts & Safe Binary Swap:** Never commit build outputs, caches, or logs. When replacing a compiled `gitmap` binary locally, ALWAYS use `gitmap swap-binary --from <built-path> --kill --force` (NEVER raw `cp`/`Copy-Item`).
- **R16 Zero Secrets in Standard Repos:** Never log, print, commit, or embed raw passwords, PATs, API keys, JWTs, private keys, or `.env` values. Offload secrets via `gitmap rs` into `repo-secrets` and verify with `python linter-scripts/check-forbidden-strings.py` + `gitmap aum search` regex scan.

### 3.3 Explicit What to Follow vs. What NOT to Follow (Embed in Every `/goal` Instruction)

| Area | ✅ WHAT TO FOLLOW (Mandatory) | ❌ WHAT NOT TO FOLLOW (TOTAL BAN — Auto-Reject) |
| :--- | :--- | :--- |
| **Ultra vs. Executor Role** | Ultra plans deeply, reads `/learn` RCAs + `strictly-avoid.md`, writes specs/plans/`/goal`, dispatches via AGM, runs `agm confirm-running`, and **STOPS** | Ultra editing application code (`cli/`, `src/`, `tests/`), running implementation builds, or skipping AGM dispatch |
| **Search & File Inspection** | `gitmap aum search "<pat>" <single-dir>`, `gitmap find`, `gitmap lf`, `gitmap cat`, `gitmap log -S`, `gitmap spec next`, `gitmap lines --max 300`, `gitmap mcp serve` | `rg`, `ripgrep`, `grep`, `git grep`, `Select-String`, `findstr`, `Get-ChildItem`, `dir`, `ls`, inline `python -c` file walks or SQLite scripts |
| **Memory & `/learn` Discipline** | Read `.ai-memory/strictly-avoid.md`, `.ai-memory/avoid/`, `.ai-memory/what-to-read.md`, `.ai-memory/rca/`, `02-spec/22-app-issues/`, `agm loop history-intel`; append new rules below `<!-- gitmap-local -->` | Overwriting `.ai-memory/strictly-avoid.md`, ignoring past RCAs, creating rogue `.ai-memory/learned/` clutter, or repeating documented mistakes |
| **Coding Guidelines** | Full 12-Pillar Matrix: `*AppError` leaf sovereignty, `Result[T]`, `types.go`, `*Params`, `byteenum`, `<=15L` funcs, `<=300L` files, `is*`/`has*` booleans, zero nested `if`, `timeutil`, SQL repos | Reducing/summarizing coding guidelines, `_ = err`, `os.Exit` in leaves, magic strings, `can`/`should`/`was`/`will` booleans, inline `if err := fn(); err != nil`, raw SQL in handlers |
| **AGM Dispatch Safety** | Auto-resolve repo (`agm orchestrate whoami --json`) + target health + latest chat; `--dry-run` first; non-cancelling FIFO (`cancel_running_first: false`); verify with `agm confirm-running` | Hardcoding wrong/temp repo paths (`Temp/...`), guessing target instance IDs, auto-cancelling active running prompts, or skipping `agm confirm-running` |
| **Compact / Combine Mode** | Only use compact pointer envelope or `agm orchestrate compact-combine` when user asks for `compact`/combine; keep 100% of coding guidelines & RCA rules intact; require pre-cancel backup if `--cancel-previous` is opted in | Stripping coding guidelines/verification gates under the excuse of "compact", or cancelling running prompts silently without backup |
| **Git, Paths & Tests** | Repo-relative paths only, UNIX LF, hermetic mocked unit tests (never mutate live OS registry/SSH/shell profiles), `gitmap cpf/cbf/cfr/cpc` atomic push, `gitmap swap-binary` | `C:\...` / `file:///` in repo files, CRLF, `git commit`, `git add -A`, colons/`:`/brackets `[...]` in commit args, touching unrelated dirty files, unmocked destructive OS tests |

---

## Phase 3: AGM Auto-Discovery, Dispatch & Live Pickup Verification (Zero Guesswork)

> **Goal of Phase 3:** Automatically discover (1) which Ultra instance & exact repo path we are running from, (2) the exact healthy target executor instance the user requested, and (3) the target's latest/active conversation — then dispatch cleanly without cancelling running prompts and PROVE live pickup via `agm confirm-running`.

### 3.1 Step 1 — Auto-Discover Caller, Real Repo Path & Target Instance State (Run First!)

```bash
# 1. Auto-detect THIS Ultra planner instance, real repoPath, and all peer instances (#1..#N)
agm orchestrate whoami --json

# 2. Inspect full live system context: instances, screenHealth (login/loading/blank), projects, running prompts, chats
agm mcp context --include-health --json

# 3. Check if a saved loop profile already remembers planner/executor/repo settings
agm loop profile show --repo . --json

# 4. Inspect target instance running/queued prompts and CDP/workspace window readiness (replace <target> e.g. 2-1868 or #2)
agm orchestrate running --instance <target> --repo . --json
agm qe status -i <target>
agm qe diagnose -i <target>
```

**MCP Equivalents (Prefer When `agm-loop` MCP Server Is Active):**
- `agm_get_caller_context` (auto-detects current instance & repo)
- `agm_get_system_context` (`{ "includeHealth": true }`)
- `agm_instances_and_models_list` / `agm_instance_health`
- `agm_resolve_latest_chat` (automatically resolves the latest conversation on the target instance for the active repo!)
- `agm_list_chats` / `agm_list_running_prompts`

> [!WARNING]
> **Temp-Path & Workspace-Window Collision Guard (Grounded RCA):**
> Before dispatching, ALWAYS verify that `resolvedRepoPath` matches the **real repository root** (e.g., `git rev-parse --show-toplevel` / `.`) and NEVER an accidental temp clone under `AppData\Local\Temp\...` or `/tmp/...`. Check `agm qe diagnose -i <target>`: if `Failure` reports `[workspace_window_unmatched]` or a different project is currently open on `<target>`, NEVER force-inject into the wrong project's active chat! Use `--dispatch-policy fifo` with explicit `--repo .` (resolved to the real repo root) and report the open-window state clearly to the user.

### 3.2 Step 2 — Validate Spec, Plan & Skills Before Dispatch

Run fast read-only validations in Ultra before sending the `/goal` instruction:
```bash
python 03-ai-scripts/53-skill-frontmatter-validator.py
python linter-scripts/check-spec-cross-links.py
python linter-scripts/check-spec-folder-refs.py
python linter-scripts/check-relative-paths.py
```

### 3.3 Step 3 — Dispatch Command Examples (Always `--dry-run` First, Then Live!)

Choose the exact AGM dispatch pattern matching the user's request. Every example below uses verified `agm` CLI flags (`agm v5.260.0+`) and `lowerCamelCase` MCP JSON.

#### Example A — Default Standard Full `/goal` Dispatch via `agm loop plan-run` (Auto Repo + Latest Conversation + Non-Cancelling FIFO)
Best when you have saved `02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md` and want AGM to auto-remember the project profile and reuse the target's latest conversation:
```bash
# Preview first (zero DB mutation, zero dispatch):
agm loop plan-run \
  --planner <self-instance-id> \
  --executor <target-instance-id> \
  --repo . \
  --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md \
  --conv-mode reuse_latest \
  --dispatch-policy fifo \
  --rounds 3 \
  --dry-run --json

# Live dispatch (after dry-run confirms exact repoPath, target instance, and prompt):
agm loop plan-run \
  --planner <self-instance-id> \
  --executor <target-instance-id> \
  --repo . \
  --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md \
  --conv-mode reuse_latest \
  --dispatch-policy fifo \
  --rounds 3 \
  --json
```
*(One-line subsequent rerun on the same project once the profile is saved:)*
```bash
agm loop rerun --repo . --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md --wait-fifo --json
```

#### Example B — Direct Non-Cancelling FIFO Send via `agm orchestrate send` or `agm handoff send`
Best when sending directly to `<target>` for the current repo `.` (auto-resolving latest conversation when `--conversation` is omitted or `latest`):
```bash
# Option B1: agm handoff send (cleanest file-based A -> B dispatch with Weighted Markdown + JSON)
agm handoff send \
  --from <self-instance-id> \
  --to <target-instance-id> \
  --repo . \
  --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md \
  --format md --dry-run

agm handoff send \
  --from <self-instance-id> \
  --to <target-instance-id> \
  --repo . \
  --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md \
  --format md --json

# Option B2: agm orchestrate send (inline prompt text + explicit FIFO policy + tag)
agm orchestrate send \
  --instance <target-instance-id> \
  --repo . \
  --conversation latest \
  --prompt "<full /goal instruction text>" \
  --dispatch-policy fifo \
  --tag plan_<nn>_goal \
  --dry-run --json

# Live (remove --dry-run):
agm orchestrate send \
  --instance <target-instance-id> \
  --repo . \
  --conversation latest \
  --prompt "<full /goal instruction text>" \
  --dispatch-policy fifo \
  --tag plan_<nn>_goal \
  --json
```
*(MCP Equivalents: `agm_handoff_send` or `agm_send_prompt_to_chat` with `{ "instanceId": "<target>", "repoPath": ".", "prompt": "<full /goal>", "dispatchPolicy": "fifo" }`.)*

#### Example C — Compact & Triple-Source Combine Examples (When User Asks for `"compact"` or Combining Queued/Running Prompts!)

**C1. Compact `/goal` Pointer Dispatch (User Asked for `"compact"`):**
Keep 100% of the unabridged spec, plan, 12-Pillar Coding Guidelines, and `/learn` RCA guardrails on disk in `02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md`, and dispatch a compact `/goal` envelope that still preserves all critical constraints:
```bash
agm orchestrate send \
  --instance <target-instance-id> \
  --repo . \
  --conversation latest \
  --dispatch-policy fifo \
  --tag plan_<nn>_compact_goal \
  --prompt "/goal Execute Plan <NN> (<slug>) Waves W01-WNN to 100% PASS on gates V01-VNN. Read and follow EVERY rule verbatim from: 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md, .ai-memory/plans/pending/<nn>-<slug>.md, and .ai-memory/plans/subtasks/<nn>-<slug>/01-verification.md. /learn MUST-OBEY: read .ai-memory/strictly-avoid.md + past RCAs cited in spec; never repeat <top RCA trap>. Non-negotiable: full 12-Pillar V6 Coding Guidelines (*AppError leaf sovereignty, <=15L funcs, <=300L files, is*/has* booleans, zero nested ifs, byteenum, SQL repos, UNIX LF, relative paths, GitMap search only, A=3 subagents, hermetic tests, local build/test, atomic gitmap cpf/cbf/cpc push)." \
  --dry-run --json
```

**C2. AGM Compact Triple-Source Combine (`agm orchestrate compact-combine` — Fuzzy Project + Running-First Conversation + Deduplicated Merge of Running + Queued + New Goal):**
```bash
# Preview compact combine (auto-resolves fuzzy project prefix & active running conversation; zero mutation):
agm orchestrate compact-combine \
  --instance <target-instance-id> \
  --project . \
  --prompt "/goal Execute Plan <NN> (<slug>) following 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md — keep all 12-Pillar V6 Coding Guidelines & /learn RCA guardrails intact." \
  --dispatch-policy merge-keep \
  --dry-run --json

# Live non-cancelling compact combine (merge-keep preserves active turn safely):
agm orchestrate compact-combine \
  --instance <target-instance-id> \
  --project . \
  --prompt "/goal Execute Plan <NN> (<slug>) following 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md — keep all 12-Pillar V6 Coding Guidelines & /learn RCA guardrails intact." \
  --dispatch-policy merge-keep \
  --json
```

**C3. Compact Combine with `agm loop plan-run` or `agm orchestrate merge-rerun`:**
```bash
# Loop plan-run with compact triple-source combine:
agm loop plan-run \
  --planner <self-instance-id> \
  --executor <target-instance-id> \
  --project . \
  --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md \
  --combine-all --compact-combine \
  --dispatch-policy merge-keep \
  --dry-run --json

# Merge last 2 or 3 prompts safely (non-cancelling default):
agm orchestrate merge-rerun \
  --instance <target-instance-id> \
  --repo . \
  --conversation latest \
  --merge-last 3 \
  --dispatch-policy merge-keep \
  --file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md \
  --dry-run --json

# ONLY if user EXPLICITLY asks to cancel & replace superseded prompts (creates mandatory pre-cancel backup snapshot first):
agm orchestrate compact-combine \
  --instance <target-instance-id> \
  --project . \
  --prompt "<compact /goal>" \
  --cancel-previous \
  --dispatch-policy merge-cancel-rerun \
  --dry-run --json
```

**C4. MCP Compact Combine (`agm_compact_combine_prompts` — `lowerCamelCase` JSON):**
```json
{
  "instanceId": "<target-instance-id>",
  "project": ".",
  "prompt": "/goal Execute Plan <NN> following 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md",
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
  --planner <self-instance-id> \
  --executor <target-instance-id> \
  --repo . \
  --goal "<concise goal>" \
  --plan-loops 2 \
  --min-confidence 98 \
  --plan-file .ai-memory/plans/pending/<nn>-<slug>.md \
  --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md \
  --json

# 2. Record audit round & auto-dispatch non-cancelling FIFO once >=98%
agm loop plan-loop audit <PL-XXXX> --round 1 --score 99 --fixes "Grounded all citations, /learn RCA guards, and V01-VNN gates" --auto-dispatch --json

# 3. Or dispatch explicitly after review:
agm loop plan-loop dispatch <PL-XXXX> --executor <target-instance-id> --dry-run --json
```

#### Example E — Optional Closed-Loop Roundtrip / Silent-Daemon PEV (ONLY When User Asks Ultra to Audit After Execution)
```bash
# Option E1: Standalone Main -> Execute -> Main/Custom Verifier roundtrip (bounded maxRounds)
agm handoff roundtrip \
  --from <self-instance-id> \
  --to <target-instance-id> \
  --return-to <self-instance-id> \
  --repo . \
  --instruction-file 02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md \
  --max-rounds 3 \
  --format md --json

# Option E2: PEV pipeline with zero-token daemon wait-owner (saves Ultra credits while executor runs!)
agm pev run \
  --planner <self-instance-id> \
  --executor <target-instance-id> \
  --repo . \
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
  <target-instance-id> \
  -p . \
  --wait-secs 30 \
  --allow-queued \
  --json

# Inspect queue state & exact promptId confirmation:
agm qe status -i <target-instance-id>
agm qe inspect <promptId> --json
```
*(MCP equivalent: `agm_confirm_running` with `{ "goal": "02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md", "instance": "<target-instance-id>", "projectPath": ".", "waitSecs": 30, "isAllowQueued": true }`.)*

- **If `state == "RunningConfirmed"` or `"Completed"`:** Dispatch succeeded live — **STOP IMMEDIATELY IN ULTRA** and emit the Phase 4 Handoff Report.
- **If `state == "QueuedPending"` with `[workspace_window_unmatched]`:** Report the exact `promptId`, the open window mismatch on `<target-instance-id>`, and the 1-line recovery command (`agm qe retry <promptId> --json` once `<target>` opens the real repo window). NEVER silently force-inject into the wrong project's chat!
- **If `state == "InstanceOffline"` or `"Stalled"`:** Check `agm instances health-check <target-instance-id> --json` and report the exact blocker honestly.

---

## Phase 4: Ultra Handoff Report & Immediate Stop (Zero Ultra Credit Waste)

Once the spec packet, master plan, subtasks, `/goal` instruction, validations, AGM dispatch, and `agm confirm-running` check are complete, **STOP IMMEDIATELY** (do NOT poll in a loop and do NOT start coding in Ultra) and output:

```markdown
### ✅ Ultra V9 Plan & AGM Handoff Summary

| Field | Value |
| :--- | :--- |
| **Ultra Planner Instance** | `<self-instance-id>` (Planning & Dispatch ONLY — zero app source files edited) |
| **Target Executor Instance** | `<target-instance-id>` (`<repo-relative-name>`) |
| **Dispatch Mode** | `<Full /goal FIFO | Compact /goal | Compact-Combine | Plan-Loop | Optional Roundtrip>` |
| **Prompt / Run ID** | `<promptId / runId / handoffId>` |
| **`agm confirm-running` State** | `<RunningConfirmed | QueuedPending | Completed | Blocker>` (`exit <code>`) |

### 📚 `/learn` Past RCAs & `strictly-avoid.md` Guardrails Embedded
- `<source file / RCA-ID>`: `<1-sentence historical trap -> concrete rule embedded in /goal>`

### 📁 Authored Spec, Plan & `/goal` Artifacts
- Spec Hub: `02-spec/21-app/<nn>-<slug>/readme.md`
- Architecture & `/learn` Spec: `02-spec/21-app/<nn>-<slug>/01-architecture-and-rca-learn-spec.md`
- Contracts & Data Spec: `02-spec/21-app/<nn>-<slug>/02-component-contracts-and-data-spec.md`
- Verification Spec (`V01`–`VNN`): `02-spec/21-app/<nn>-<slug>/03-verification-and-testing-spec.md`
- Self-Contained `/goal` Instruction: `02-spec/21-app/<nn>-<slug>/04-goal-ai-execution-instructions.md`
- Master Plan (`N_PLAN` steps): `.ai-memory/plans/pending/<nn>-<slug>.md`
- Subtasks & Ledger: `.ai-memory/plans/subtasks/<nn>-<slug>/00-start-here.md` & `01-verification.md`

### ✅ Validation & Safety Confirmation
- `53-skill-frontmatter-validator.py` -> `exit 0` (when skills touched)
- `check-spec-cross-links.py` / `check-spec-folder-refs.py` / `check-relative-paths.py` -> `exit 0`
- Confirmed: zero application source files modified in Ultra; zero pre-existing uncommitted files touched; zero active prompts cancelled on target instance.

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

## 5. Final Non-Negotiable Self-Audit Before Ending Ultra Turn

- [ ] **Top-Instruction Priority Honored:** Every directive, target instance, compact flag, and constraint above this prompt was obeyed verbatim.
- [ ] **800-Step Dual-Phase & `PLAN_COMPLETE_GATE` Passed:** Phase 1 (`P001–P400`, effort-proportional) completed 100% locally in Ultra; Phase 2 (`E001–E400`, effort-proportional, zero filler) is atomic for low-tier models; all 7 `PLAN_COMPLETE_GATE` checks (mapping, 4-part RCAs, staged `assets/`, linters, Gap Analysis `P350–P400`, `--dry-run`, user-approval hold if requested) passed BEFORE any live dispatch.
- [ ] **Zero App Code Executed in Ultra:** Ultra authored specs, plans, subtasks, and `/goal` instructions ONLY — zero edits to application source code, zero unrequested local builds/tests, zero unrelated dirty files touched.
- [ ] **3-Stage `/learn` Loop Executed:** Read `.ai-memory/strictly-avoid.md`, `.ai-memory/avoid/`, past RCAs (`.ai-memory/rca/`, `02-spec/22-app-issues/`), and `agm loop history-intel`; embedded concrete never-repeat guardrails and outbound `/learn` persistence rules into `04-goal-ai-execution-instructions.md`.
- [ ] **Zero Coding Guideline Reduction (Stack-Adaptive):** All 12 Pillars of V6 Coding Guidelines + target-repo Stack Overrides (`Antigravity-Manager` Rust/TS `agm test`, `gitmap` Go, `bug-reporting-api` PHP), `R1`–`R16`, and explicit `What to Follow / What NOT to Follow` checklists are intact in the dispatched `/goal` instruction.
- [ ] **Mandatory Subagents Used (`A = 3`):** Discovery (`research`) and disjoint Spec/Plan authoring (`self`) used real `invoke_subagent` calls with zero file overlap and zero worker git commands.
- [ ] **SSOT-First & Multi-Repo Ordering Honored:** Any V9 update edited `gitmap` (Root SSOT) first and synced to fleet repos; multi-repo plans order waves by dependency with per-repo atomic commits.
- [ ] **AGM Auto-Discovery & Safe Dispatch Verified:** Verified real repo path (no temp-path collision), ran `--dry-run`, held live dispatch if user requested review/discussion, OR (when authorized) dispatched non-cancelling FIFO, confirmed live status via `agm confirm-running`, and stopped immediately in Ultra.
- [ ] **Path, LF & Secret Hygiene Verified:** Strictly repo-relative paths (zero drive letters or `file:///` in repo files), pure UNIX LF (`\n`), lowercase filenames, and zero secrets anywhere.
