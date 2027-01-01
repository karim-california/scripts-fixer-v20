# AI Merge Hunk Packet: `skill.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+   800-step dual-phase Ultra Plan-First, /learn-driven, and AGM Cross-Instance
+   Dispatch engine (V9 v9.1.0). Completes Phase 1 planning (P001-P400) 100% in
+   the running Ultra instance with PLAN_COMPLETE_GATE and Gap Analysis before
+   dispatching Phase 2 atomic execution (E001-E400, effort-proportional) to the
+   target instance via AGM.
+ # Execute Parent Task V9 (`v9.1.0`) — 800-Step Dual-Phase Ultra Plan-First, `/learn` RCA & AGM `/goal` Dispatch
+ 1. **800-Step Dual-Phase Contract (`P001–P400` HERE + `E001–E400` Target Instance):**
+    - **Phase 1 (`P001..P400`, ceiling `400` steps — 100% HERE in Ultra):** Run discovery (`A = 3` `research`), 3-stage `/learn` RCA & `strictly-avoid.md` audit, stage all uploaded screenshots into `02-spec/21-app/<nn>-<slug>/assets/`, author canonical spec (`02-spec/21-app/<nn>-<slug>/`), atomic step plan (`.ai-memory/plans/pending/<nn>-<slug>.md`), subtasks & ledger (`.ai-memory/plans/subtasks/<nn>-<slug>/`), unabridged `/goal` instruction (`04-goal-ai-execution-instructions.md`), and **Blind-Verifier Gap Analysis (`P350..P400`, `>=98%` low-tier readiness)**. Do **NOT** edit application source files (`cli/`, `src/`, `app/`, `tests/`, `scripts/`), run implementation builds, or touch unrelated dirty files in Ultra.
+    - **Phase 2 (`E001..E400`, ceiling `400` steps — Target Executor Instance):** Every step is atomic (exact file, line range, symbol, edit, 1-command check). **Effort-proportional:** if execution finishes cleanly in fewer steps, zero artificial padding/filler.
+    - **`PLAN_COMPLETE_GATE` (Anti-Premature-Dispatch):** Live dispatch is FORBIDDEN until all 7 checks pass (`REQ-01..NN` mapped, 4-part RCAs grounded on HEAD, images staged in `assets/`, linters exit `0`, Gap Analysis reports `0` critical gaps, `--dry-run` passes, and if the user asked to review/discuss or ambiguities remain, **HOLD live dispatch after `--dry-run`**).
+    - **Auditable Stop-and-Replan:** Default stays non-cancelling FIFO (`cancel_running_first: false`). If the user explicitly asks to stop a mistaken prior dispatch first, inspect `agm orchestrate running` + `agm qe status`, stop with explicit audit reason, finish Phase 1 locally here, then re-dispatch.
+    - **SSOT-First & Multi-Repo Ordering:** Edit V9 in `gitmap` (Root SSOT) FIRST and sync to fleet repos. Order multi-repo waves by dependency (`API -> Client -> Spec/Docs`) with separate atomic commits per repo.
+ 3. **Zero Coding Guideline Reduction (Stack-Adaptive 12-Pillar V6 Matrix):**
+    - Embed ALL 12 V6 Coding Guideline pillars + explicit `What to Follow` vs `What NOT to Follow` checklists + **target-repo Stack Overrides** into the `/goal` instruction:
+      - *Universal:* leaf error sovereignty (zero `_ = err`, zero `os.Exit` in leaves, typed `ExitCodeType`), `Result[T]` + `types.go`, `*Params` structs (`>2–3` args), zero magic strings + PascalCase `Type` enums, `<=15L` functions (`<=8L` ideal), `<=300L` files (`.tsx <=100L`), blank lines before `if`/after `}`/before `return`, `is*`/`has*` positive booleans only + zero nested `if`s, centralized `timeutil`, zero inline `if err := fn(); err != nil`, multiline args (`>2`), SQL Repository Pattern + enum dispatch, UNIX LF, strict repo-relative paths, GitMap search primacy, local build/test (`R1`), hermetic unit tests, atomic `gitmap cpf/cbf/cfr/cpc` push (`No Push = Not Done`).
+      - *`Antigravity-Manager` (Rust/TS Tauri):* Rust `AppError` / `record_ignored` + `// Justification:`, TS `useErrorStore`, **mandatory `agm test enqueue --stdin && agm test`** (ban raw `cargo test`/`npm run build`/`--force`), separate test files.
+      - *`gitmap` (Go):* `*appfault.AppError`, `Result[T]`, `byteenum`, `go test`, `gitmap swap-binary`.
+      - *`bug-reporting-api` (PHP/Laravel):* `ServiceResult` + `AppError` + `ErrorCodeType` + `HttpStatusType` + PHPUnit.
```
