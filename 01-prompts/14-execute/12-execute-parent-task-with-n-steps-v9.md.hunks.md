# AI Merge Hunk Packet: `12-execute-parent-task-with-n-steps-v9.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ MODE            = ULTRA_PLAN_AND_DISPATCH  (Plan 100% in current Ultra/Orchestrator instance; NEVER edit implementation code in Ultra)
+ TOTAL_CEILING   = 800                      (Dual-phase ceiling: 400 Planning steps HERE + 400 Execution steps in target instance)
+ PHASE_1_PLAN    = 400                      (Steps P001..P400 — 100% HERE in Ultra before ANY dispatch; zero premature sends!)
+ PHASE_2_EXEC    = 400                      (Steps E001..E400 — Atomic steps in target instance; effort-proportional, zero filler)
+ PLAN_GATE       = PLAN_COMPLETE_GATE       (Hard ban on live dispatch until Phase 1 artifacts, linters, Gap Analysis & --dry-run pass)
+ VERIFY_GATE     = agm confirm-running      (Mandatory 4-source live pickup verification after every live AGM dispatch)
+ > **Prompt Version:** 9.1.0 (800-Step Dual-Phase Ultra Planner: P001–P400 HERE + E001–E400 Target Executor + `PLAN_COMPLETE_GATE` + Stack-Adaptive Guidelines + `/learn` RCA Engine + AGM Cross-Instance `/goal` Dispatcher)
+ ## 2.5 Mandatory 800-Step Dual-Phase Architecture, `PLAN_COMPLETE_GATE` & Multi-Repo Rules (`v9.1.0`)
+ ### A. 800-Step Dual-Phase Budget (`P001–P400` HERE + `E001–E400` Target Instance)
+ - **Phase 1 — Deep Ultra Planning (`P001..P400`, ceiling `400` steps, 100% HERE in the running Ultra instance):**
+   - Covers Turn-1 Deep Comprehension, `A = 3` read-only `research` subagents, 3-Stage Inbound `/learn` RCA & `strictly-avoid.md` audit, staging **all uploaded screenshots** into `02-spec/21-app/<nn>-<slug>/assets/` (with strictly relative Markdown links), `A = 3` disjoint `self` spec-author subagents, Master Plan (`E001..E_N`), `04-goal-ai-execution-instructions.md`, and **Blind-Verifier Gap Analysis (`P350..P400`, target `>= 98%` low-tier readiness)**.
+   - **Effort-Proportional Rule (Phase 1):** Use as many planning steps as genuinely needed (up to `400`) — never rush to dispatch before every file:line citation, RCA, and contract is verified on disk.
+ - **Phase 2 — Atomic Target Execution (`E001..E400`, ceiling `400` steps, runs in target instance e.g. `#4`):**
+   - Every step `E001..E_N` is **atomic and self-contained**: exact repo-relative file path, verified line range, symbol name, concrete edit, wave ID (`W01..WNN`), `PARALLEL` vs `SEQUENTIAL`, and 1-command verification check so low-tier models (`Gemini Hydrogen Low / Flash`) cannot drift.
+   - **Effort-Proportional Rule (Phase 2):** If the task completes cleanly in fewer steps (e.g., `45` or `120` steps), finish in that exact count with **ZERO artificial padding or filler steps**. Complex multi-repo work may use up to `400` execution steps.
+ ### B. Hard `PLAN_COMPLETE_GATE` (Anti-Premature-Dispatch Gate)
+ Live AGM dispatch to the target instance is **STRICTLY FORBIDDEN** until ALL 7 checks pass in the running Ultra instance:
+ 1. Every sentence/clause of the user request maps to an explicit `REQ-01..REQ-NN` entry in `readme.md` and `04-goal-ai-execution-instructions.md`.
+ 2. Every bug/regression has a grounded **4-part RCA** citing real current-`HEAD` file paths and line ranges (zero guessed paths or stale quotes).
+ 3. All user-uploaded screenshots are staged inside `02-spec/21-app/<nn>-<slug>/assets/` with strictly relative links.
+ 4. All relevant spec, cross-link, relative-path, and skill-frontmatter linters exit `0`.
+ 5. **Blind-Verifier Gap Analysis (`P350..P400`)** reports **`0` critical gaps**, zero drifted citations, and unambiguous instructions for low-tier models.
+ 6. `--dry-run --json` dispatch succeeds and prints the exact verified `repoPath` and target instance.
+ 7. If the user explicitly asked to review/discuss the task list first OR unresolved product ambiguities remain, **STOP after `--dry-run`** and wait for user approval before executing live dispatch.
+ ### C. Auditable User-Authorized Stop-and-Replan Protocol
+ - **Default stays non-cancelling FIFO (`cancel_running_first: false`).**
+ - When the user explicitly orders stopping a mistaken prior dispatch so Ultra can re-plan locally first:
+   1. Inspect live target state: `agm orchestrate running --instance <target> --json` and `agm qe status -i <target>`.
+   2. Only after explicit user directive, record the audit reason and stop the mistaken queued/running dispatch via AGM (`agm orchestrate stop-running` / explicit Stop action with audit trail). Never cancel silently.
+   3. Complete Phase 1 (`P001..P400`) locally here in Ultra and pass `PLAN_COMPLETE_GATE` before re-dispatching.
+ ### D. Multi-Repo Wave Ordering & SSOT-First Self-Update Rules
+ - **Multi-Repo Wave Ordering:** When a plan spans multiple repositories (e.g., `bug-reporting-api` -> `Antigravity-Manager` -> `gitmap`), organize waves strictly in dependency order (server/API contract first, client/UI second, shared spec/design-system docs alongside or third), with **separate atomic GitMap commits and pushes per repository**.
+ - **SSOT-First Self-Update Rule:** Any change to Execute V9 itself (`.md` prompt or `skill.md`) MUST be authored in `gitmap` (Root SSOT) FIRST and mirrored identically to `.agents/skills/`, `.cursor/skills/`, and `01-prompts/14-execute/` across connected repositories.
+ ### 3.0 Target-Repo Stack Overrides (Auto-Load from Repo `agents.md` / `.ai-memory/coding-guidelines.md`)
+ Always pair the Universal 12-Pillar Matrix below with the target repository's native stack rules so zero cross-language contradictions occur:
+ - **`Antigravity-Manager` (Rust + TypeScript/React + Tauri):**
+   - **Rust (`src-tauri/`):** Return `AppError` / `AppResult` with context; genuinely best-effort ops require BOTH `record_ignored(...)` AND a one-line `// Justification:` comment.
+   - **TypeScript (`src/`):** Route failures through `useErrorStore.getState()` (`captureError` for user-facing, `trackWarning` for benign/best-effort — never bare `catch {}`).
+   - **Test/Build Gate:** TOTAL BAN on raw `cargo test`, `cargo build`, `npm run build`, `npx tsc --noEmit`, or `--force`. Submit manifests via `agm test enqueue --stdin && agm test`, keep tests in dedicated separate files (`*_tests.rs`, `*.test.ts(x)`), and enforce `total_ram_gb > 12.0` free-RAM bypass.
+ - **`gitmap` (Go CLI):**
+   - `*appfault.AppError` / `Result[T]`, centralized `types.go`, Go `byteenum` (`enum.spec.json` + `03-ai-scripts/82-go-byte-enum-generator.py`), `go test`, and `gitmap swap-binary --from <built-path> --kill --force` for binary swaps.
+ - **`bug-reporting-api` (PHP / Laravel):**
+   - `ServiceResult` + `AppError` + `ErrorCodeType` + `HttpStatusType`, strict DTO validation, zero raw secret logging, and PHPUnit verification.
+ - [ ] **800-Step Dual-Phase & `PLAN_COMPLETE_GATE` Passed:** Phase 1 (`P001–P400`, effort-proportional) completed 100% locally in Ultra; Phase 2 (`E001–E400`, effort-proportional, zero filler) is atomic for low-tier models; all 7 `PLAN_COMPLETE_GATE` checks (mapping, 4-part RCAs, staged `assets/`, linters, Gap Analysis `P350–P400`, `--dry-run`, user-approval hold if requested) passed BEFORE any live dispatch.
+ - [ ] **Zero Coding Guideline Reduction (Stack-Adaptive):** All 12 Pillars of V6 Coding Guidelines + target-repo Stack Overrides (`Antigravity-Manager` Rust/TS `agm test`, `gitmap` Go, `bug-reporting-api` PHP), `R1`–`R16`, and explicit `What to Follow / What NOT to Follow` checklists are intact in the dispatched `/goal` instruction.
+ - [ ] **SSOT-First & Multi-Repo Ordering Honored:** Any V9 update edited `gitmap` (Root SSOT) first and synced to fleet repos; multi-repo plans order waves by dependency with per-repo atomic commits.
+ - [ ] **AGM Auto-Discovery & Safe Dispatch Verified:** Verified real repo path (no temp-path collision), ran `--dry-run`, held live dispatch if user requested review/discussion, OR (when authorized) dispatched non-cancelling FIFO, confirmed live status via `agm confirm-running`, and stopped immediately in Ultra.
```
