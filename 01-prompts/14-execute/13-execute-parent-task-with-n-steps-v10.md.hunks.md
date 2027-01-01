# AI Merge Hunk Packet: `13-execute-parent-task-with-n-steps-v10.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ PROMPT_VERSION  = 10.2.0                                (Full V6 Weighted-Task, Self-Loop, Heatmap, 4-Table & Accountability Parity + V10 Closed-Loop)
+ PHASE_2_EXEC    = 400                                   (Steps E001..E400 — Atomic steps in Executor; weighted per-task budgets + Mandatory Return)
+ MAX_ROUNDS      = 3                                     (Hard anti-infinite-loop cap; self-loop continuously until all weighted Tasks PASS or maxRounds)
+ CAPACITY        = A × H = 6                             (Concurrent operations during Ultra Discovery & Spec Authoring; zero idle slots)
+ SELF_LOOP_RULE  = NO_EARLY_STOP                         (Every discrete user item gets its own weighted Task-01..NN — NEVER fold items or stop early!)
+ > **Prompt Version:** 10.2.0 (Full V6 Parity — Weighted First-Class `Task-01..Task-NN`, Continuous Anti-Early-Stop Self-Loop, SQLite Task DB & Cognitive Heatmap, `mbud` Red Alert, 4 Completion Tables, Masked Verification Script, Verbatim Accountability Block + Closed-Loop Origin-Aware 800-Step Engine: `P001–P400` Origin Planning + Origin Return-Address Envelope + `PLAN_COMPLETE_GATE` + `E001–E400` Target Execution + Mandatory Executor Return-to-Sender Handoff + Skeptical Origin Verification on `HEAD` + Autonomous Bounded Delta-Plan Loop + Stack-Adaptive 12-Pillar Guidelines + 3-Stage `/learn` RCA Engine)
+ > **MANDATORY V6 WEIGHTED-TASK RULE (ZERO FOLDING / ZERO SUBTASK-ONLY SHORTCUTS):** Every discrete user request item, screenshot issue, endpoint, UI fix, spec/doc ask, and sync ask MUST receive its **OWN** top-level numbered `Task-01..Task-NN` entry below with explicit **Weight**, **Dedicated Step Allocation**, **Intent & Technical Deliverables**, **Negative Boundaries & Invariants**, **Disjoint File Boundaries**, and **Verification Evidence Contract**. Never squash multiple items into a single task or demote a primary item to a thin subtask. Never stop early until every `Task-XX` reaches verified `PASS`.
+    - **State:** `[IN PROGRESS — DISCOVERY]`
+    - **Understood / AI Comprehension:** `[YES]` — [1–2 concise sentences citing exact user screenshots/clauses and proving deep understanding of intent, scope, and verified constraints]
+    - **Azure AI / Model Runtime Context:** [Explicitly document Azure AI, Azure OpenAI, target executor instance/model context, or state `N/A — Local CLI/GitMap`]
+    - **Weight & Step Allocation:** `[Weight: Critical | High | Standard]` — Planning `Pxxx..Pyyy` | Execution `Exxx..Eyyy` (`>= N` dedicated atomic steps; self-loop until verified `PASS`)
+    - **Intent & Technical Deliverables:**
+      - [Clear statement of technical goal and deliverable artifacts]
+      - [Precise implementation scope: functions, types, schemas, UI components, or prompt sections being added/edited]
+      - [Quantifiable success metrics: line count, field completeness, schema/token compliance, screenshot proof]
+    - **Negative Boundaries & Invariants:**
+      - [Explicit list of things this task MUST NOT do, alter, or break]
+      - [Untouchable files, reserved packages, static line caps, or excluded dependencies]
+      - [Invariants that must remain preserved after modification]
+    - **Disjoint File Boundaries:**
+      - `Owned Files (Exclusive):` `[strictly/relative/path/to/file-01.ext]`, `[strictly/relative/path/to/file-02.ext]`
+      - `Read-Only Context Files:` `[strictly/relative/path/to/reference.md]`
+    - **Verification Evidence Contract:**
+      - [Exact command, test suite, or Playwright PNG check proving completion]
+      - [Expected exit code: e.g. `exit 0`]
+      - [Required diffstat, structural regex, or visual `read_file` confirmation]
+ 2. **Task-02: [Descriptive Task Title]**
+    - **State:** `[QUEUED — EXECUTING NOW WITHOUT USER PROMPT]`
+    - **Understood / AI Comprehension:** `[YES]` — [1–2 concise sentences citing exact user screenshots/clauses and proving deep understanding]
+    - **Azure AI / Model Runtime Context:** [Explicitly document runtime/model context or `N/A — Local CLI/GitMap`]
+    - **Weight & Step Allocation:** `[Weight: Critical | High | Standard]` — Planning `Pxxx..Pyyy` | Execution `Exxx..Eyyy`
+    - **Intent & Technical Deliverables:**
+      - [Concrete deliverable bullets with exact symbols/components/schemas]
+    - **Negative Boundaries & Invariants:**
+      - [Explicit MUST-NOT bullets, line caps, and untouchable files]
+    - **Disjoint File Boundaries:**
+      - `Owned Files (Exclusive):` `[strictly/relative/path/to/file-03.ext]`
+      - `Read-Only Context Files:` `[strictly/relative/path/to/reference.md]`
+    - **Verification Evidence Contract:**
+      - [Exact verification command, expected `exit 0`, and evidence artifact]
+ 4. Commit & push ONLY task-owned files immediately once written via atomic GitMap semantic verbs (`gitmap cpf`/`cbf`/`cfr`/`cpc` — `"No Push = Not Done"`), then record `<headSha>` (`git rev-parse HEAD`). **Immediate Commit-When-Written Mandate (Multi-Agent / Multi-Instance):** Code does NOT have to be perfect to commit, and NEVER wait for blocked/deferred tests or other agents'/instances' dirty or pre-staged WIP to clear; stage strictly explicit task-owned paths and mark any unverified/env-blocked tests honestly as `NOT DONE` / `IN_PROGRESS`.
+ ## 6. V10.1 Precision, Strict `RCA` 4+1, Folder Separation & Design Glow Rules (`Spec 593`)
+ ### 6.1 Mandatory Turn-1 Task List (`PLAN_COMPLETE_GATE #1`)
+ - Before editing any source file, emit a numbered `Task-01..Task-NN` table mapping **1:1** to every prompt requirement, acceptance criterion, owner wave, target path, and verification command.
+ - Enforce `PLAN_COMPLETE_GATE #1`: fail and stop if any user requirement lacks a `Task-XX` row, owner wave, target path, or verification command. Keep `Task-01..Task-NN` pinned in the plan ledger until every row reaches `PASS` with concrete tool output.
+ ### 6.2 Low-Tier Gemini Hydrogen Low/Medium Precision Contract
+ Every micro-batch (`<= 5-8` files per wave) handed to a worker or low-tier model MUST specify all 6 fields before editing:
+ 1. **Exact repo-relative path** and verified `file:line` range (zero guessed paths).
+ 2. **Exact symbol / selector / route / table name** to modify.
+ 3. **Concrete Before/After patch spec** (minimal surgical diff, zero vague prose).
+ 4. **Static cap check** (function/file line limit, zero nested `if`, UNIX LF, positive `is*`/`has*` booleans).
+ 5. **1-line verification command** (compile, lint, test, or CI script).
+ 6. **Bounded micro-batch size** (`<= 5-8` files; split larger work across sequential waves).
+ ### 6.3 Strict `RCA` 4+1 Structure & Inbound Learning Gate
+ Always spell the acronym **`RCA`** (Root Cause Analysis) accurately across all prompts, skills, memory files, and commit messages. Every bug, regression, or failed gate MUST record the **4+1 structure**:
+ - **(1) What:** Exact symptom, failing command/UI state, and affected repo/file/line.
+ - **(2) Why:** Verified underlying root cause (backed by read evidence, zero guessing).
+ - **(3) How:** Mechanism by which the defect manifested at runtime, build, or visual render.
+ - **(4) Solution:** Surgical code/config/spec change plus verification proof.
+ - **+ (5) What to learn:** Reusable prevention rule appended below `<!-- gitmap-local -->` in `.ai-memory/strictly-avoid.md` (with detailed records stored in `.ai-memory/rca/` or `02-spec/22-app-issues/`).
+ ### 6.4 Folder Separation Rule
+ - **Simple Concise Index:** `.ai-memory/plans/pending/<nn>-<slug>.md` (`<= 90L` checklist, wave mapping, status, and links only).
+ - **Deep Exhaustive Spec:** `02-spec/21-app/<nn>-<slug>/` (modular `readme.md` + numbered sub-specs `<= 195L` each) with atomic wave steps in `.ai-memory/plans/subtasks/<nn>-<slug>/` and gate table `02-verification.md` (`NOT DONE` until real evidence pasted).
+ ### 6.5 UI/UX Design-System References, Memory Preservation & Verification Gates
+ - Load only matching contracts from `02-spec/07-design-system/`: `00-universal-ai-contract.md`, `47-css3-03s-motion-waterdrop-and-glow-restraint.md`, `53-hover-progress-and-design-logger.md`, `69-glossy-buttons-tables-modals-and-states.md`, `80-github-dark-hc-menu-hygiene-and-notification-ux.md`, `81-obsidian-top-glow-capsule-alignment-and-menu-hygiene.md`, `82-inline-badge-alignment-icon-compact-menus-and-live-builder.md`, and `83-session-track-two-state-hover-glow-and-compact-icon-bars.md` alongside `D-THEME-31`.
+ - Never delete prior specs, `.ai-memory/` records, or frozen V6–V9 execute prompts.
+ - Inspect `git status -s` first; never revert or `git add -A` over unrelated pre-existing dirty files.
+ - Require `02-verification.md` (`V01..VNN` real command outputs) + Playwright PNG visual inspection via `read_file` before release, and close only after Origin acknowledges Return-to-Sender.
+ ## 7. SQLite Task DB, Tree Swarm Dynamic Join & Cognitive Heatmap Telemetry (Restored from V6)
+ 1. **SQLite Task DB Initialization & Weighted First-Class Tasks:**
+    - Initialize or resume task state via compiled Go SQLite task manager:
+      gitmap agent task init --name "<task name>" --budget 400
+      gitmap agent task status
+      gitmap agent subtask add --json '[{"code":"Task-01","title":"<title>","owned_files":["<rel-paths>"],"agent_role":"Worker 01"}]'
+    - Track every weighted `Task-01..Task-NN` individually — NEVER merge multiple user requests into one row and NEVER use raw `python -c "import sqlite3..."`.
+ 2. **Pre-Action Cognitive Heatmap & File Contention Leases:**
+    - Preflight: `gitmap heatmap status`, `gitmap heatmap tables`, `gitmap agent heatmap`, `gitmap heatmap tree`.
+    - Before reading/editing any file: `gitmap heatmap log --task <slug> --action <READ|EDIT|CREATE|DELETE> --file <path> --state <STATE> --expected "<goal>"`.
+    - After subagent completion: `gitmap heatmap update --id <id> --outcome "<outcome>" --met true`.
+    - Before committing/returning: `gitmap heatmap tree --task <slug>` and `gitmap heatmap status --task <slug>`.
+ 3. **Zero-Idle Immediate Dynamic Respawn & Continuous Anti-Early-Stop Self-Loop (`A = 3, H = 2, Capacity = 6`):**
+    - Never wait for an entire 3-agent wave to finish. When ANY single worker finishes, immediately spawn a replacement worker for the next pending `Task-XX`, OR command it into **Collaborative Assistant Mode** (`gitmap agent subtask join --subtask <id> --agent "Worker <NN>" --role "Assistant: <focus>"`) for parallel reading, memory/RCA authoring, companion lints, or disjoint file partitioning.
+    - **TOTAL BAN on Quick/Early Stopping:** Do NOT terminate, emit a completion summary, or stop looping while ANY weighted `Task-01..Task-NN`, spec requirement, verification gate `V01..VNN`, or Return-to-Sender check remains incomplete or unverified. Self-loop continuously through all allocated steps (`P001..P400`, `E001..E400`, and bounded `Delta Plan Round N+1` up to `maxRounds`).
+ ## 8. 100% Ambiguity ("mbud") Red Alert Protocol (Restored from V6 R14)
+ - Resolve easily deduced codebase facts autonomously via GitMap search (`gitmap aum search`, `gitmap find`, `gitmap lf`, `gitmap cat`).
+ - When a critical asset, screenshot, hook, or credential genuinely cannot be found after exhaustive search, NEVER guess or hallucinate — immediately emit this visible red callout AND persist it to `.ai-memory/ambiguity/new/<nn>-<slug>-ambiguity.md`:
+ > <span style="color:red; font-size:1.15em; font-weight:bold;">🚨 UNRESOLVED AMBIGUITY / MISSING ASSET (mbud)</span>
+ > **Could Not Find:** [Exact asset name, screenshot, or event identifier]
+ > **Searched Locations:** [Paths and GitMap search queries attempted]
+ > **Question to Owner:** "Where did you put it? How did you put it?"
+ > **Possible Solutions / Suggestions:**
+ > 1. [Suggestion A]
+ > 2. [Suggestion B]
+ > 3. [Suggestion C]
+ - Proceed autonomously with safe non-destructive defaults unless the user explicitly instructed "Ask me the question".
+ ## 9. Mandatory 4 Completion Tables, Masked Verification Script & Independent AI Audit Prompt (Restored from V6 §§9, 17, 18)
+ Before concluding execution (or Phase 3 Origin `GREEN` verdict), render ALL four tables vertically (one bullet/row per weighted `Task-01..Task-NN`; TOTAL BAN on horizontal run-on task concatenation):
+ ### Table 1: Task Execution & Verification Matrix
+ | Task ID | Weight / Step Budget | Assigned Agent / Role | Verification Evidence & Exit Code | Heatmap Action ID | Status |
+ | :--- | :--- | :--- | :--- | :--- | :--- |
+ | `Task-01` | `Critical · E001..E080` | `Worker 01` | Real command/PNG proof (`exit 0`) | `act-<id>` | `✅ COMPLETED` |
+ ### Table 2: Coding Guidelines & Invariants Compliance Table
+ | Guideline / Invariant | Status | Verification Detail / Proof |
+ | **Leaf Error Sovereignty & `*AppError`** | `✅ COMPLIANT` | Zero swallowed errors, zero `os.Exit` in leaves, typed `ExitCodeType` |
+ | **Function (`<= 15L`) & File (`<= 300L` / `.tsx <= 100L`) Caps** | `✅ COMPLIANT` | Verified via `gitmap lines --max 300 -r <path>` |
+ | **Zero Nested `if`s & Positive `is*`/`has*` Booleans** | `✅ COMPLIANT` | Flattened guards, zero `isNot*` / `!isSuccess` / `== true` |
+ | **Parameter Structs (`>2-3` Args) & Multiline Calls** | `✅ COMPLIANT` | Dedicated `*Params` structs + one arg per line |
+ | **Strict Relative Paths, UNIX LF & Lowercase** | `✅ COMPLIANT` | Zero drive letters, zero `file` URIs, zero CRLF |
+ | **Worker Git Ban & Disjoint Ownership** | `✅ COMPLIANT` | Zero git commands in subagents; single owner per file |
+ ### Table 3: File Ownership & Boundary Audit
+ | Modified File Path | Owning Subagent / Role | Action (`READ`/`EDIT`/`CREATE`) | Boundary Check | Diffstat |
+ | :--- | :--- | :--- | :--- | :--- |
+ | `relative/path/to/file.ext` | `Worker 01` | `EDIT` | `✅ DISJOINT (Single Owner)` | `+X, -Y` |
+ ### Table 4: Git Delivery & Upstream Invariant Table
+ | Delivery Invariant | Requirement | Status | Verification Proof |
+ | :--- | :--- | :--- | :--- |
+ | **Semantic Commit Verb & Format** | `cpf`/`cbf`/`cfr`/`cpc`/`cpr` `"<Module> - <summary>"` (no `:`, no `[...]`, no `commit` module) | `✅ VERIFIED` | Commit SHA recorded |
+ | **Bot Identity & Provenance** | `gitmap-bot <info@rgitmap.com>` + `--ai-agent <name>` | `✅ VERIFIED` | `gitmap user info` |
+ | **Working Tree & Upstream Push** | Clean task-owned tree + pushed upstream (`No Push = Not Done`) | `✅ VERIFIED` | `origin/main` synced |
+ | **V10 Return-to-Sender** | Returned to `originInstanceId` + `agm confirm-running` | `✅ VERIFIED` | `handoffId` / `promptId` |
+ ### Masked Verification Script (Zero Plaintext Secrets)
+ gitmap status --dirty --compact
+ gitmap user info
+ gitmap heatmap status --task "<task-slug>"
+ gitmap aum search "file:///" <folder> -e <ext>
+ gitmap aum search "C:\\" <folder> -e <ext>
+ gitmap has-any-updates
+ - **Independent AI Verification Prompt:** Emit a self-contained audit prompt linking the canonical spec, consolidated plan, `02-verification.md`, and modified files with explicit `Task-01..Task-NN` score criteria.
+ - **AI Fix Scripts Memory (Reuse First):** Scan `03-ai-scripts/readme.md` before writing temporary code; keep reusable Python helpers under `03-ai-scripts/`.
+ ## 10. Non-Negotiable Coding Guidelines & Anti-Hallucination Checklists (Restored from V6 §§12–14)
+ [/goal](slashCommand;goal) Reject any subagent output failing ANY box below:
+ - [ ] Every user item received its own weighted `Task-01..Task-NN` with full V6 7-field schema and dedicated step budget (zero folding / zero early stop).
+ - [ ] `invoke_subagent` (`A = 3, H = 2, Capacity = 6`) genuinely called in Discovery, Spec Authoring, and Execution with dynamic respawn & zero solo execution.
+ - [ ] Strictly valid `TypeName` (`"research"` or `"self"`), zero read-only writes, zero file-write collisions, zero worker `git` commands.
+ - [ ] All 12 Pillars + Stack Overrides + `types.go` + `timeutil` + zero inline `if err := fn();` + SQL repository isolation + zero swallowed `db.Close()`.
+ - [ ] Blast radius checked via `gitmap aum search` (zero `rg`/`grep`/`Select-String`/`Get-ChildItem`/`python -c`); zero `TODO`/placeholder `[N]` stubs left behind.
+ - [ ] Every bug/regression recorded as strict 4+1 `RCA` (**What**, **Why**, **How**, **Solution**, **+ What to learn**) — never misspelled acronym — and durable rules appended below `<!-- gitmap-local -->` in `.ai-memory/strictly-avoid.md`.
+ - [ ] All new files linked in `readme.md` / `what-to-read.md`, UNIX LF, strictly repo-relative paths, lowercase filenames, zero secrets (`gitmap rs`).
+ - [ ] Atomic GitMap commit & push completed (`No Push = Not Done`), zero unrequested releases, zero per-file commits, zero unrelated dirty-file sweeps.
+ - [ ] Mandatory V10 Return-to-Sender executed back to `originInstanceId` with `agm confirm-running` proof.
+ ## MUST FOLLOW NON-NEGOTIABLE
+ Listen, past runs of these turns have been sloppy and stupid as fuck: wrong step counts, partial task lists dumped into chat instead of files, plans and session summaries half-filled with "[N]" placeholders, folders skimmed, open ambiguities ignored, CI/CD issues and `plans/subtasks/` forgotten, user commands dropped, coding guidelines bypassed, detailed specs chopped and summarized into useless junk, uppercase readme.md files left uncorrected, `.ai-memory/learned/` created by accident, `strictly-avoid.md` overwritten, and explicit user instructions softened after being told not to. WTF. How on earth are you reverting to this carelessness, are you stupid?? Stop doing that, you stupid fuck. Read the whole codebase, read every folder in `02-spec/` and `.ai-memory/`, confirm root `readme.md` is strictly lowercase, find the root cause in one sentence, capture commands, issues, and pending tasks without omitting a single item, write the spec files and memory files in the right paths, update every index in the same turn, sync `readme.md` with `what-to-read.md`, preserve detailed specs verbatim with zero truncation, group commits with clear messages, and push everything to git before ending. Going deep IS the job. If you are not going deep, you are not doing the job. Violating this is auto-reject on the same tier as RULE 0. Avoid stupidity and being careless, you stupid fuck. Where is your attention, are you stupid? Tell me. Your stupidity is going on top of my head. Where did you learn this stupidity? If I could find you, I could slap you.
```
