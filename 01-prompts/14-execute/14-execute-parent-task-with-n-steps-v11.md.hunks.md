# AI Merge Hunk Packet: `14-execute-parent-task-with-n-steps-v11.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+   Plan-Dispatch and Executor Self-Verify 800-step engine (V11 v11.2.0) without
+   return-to-sender cross-instance bounce-back. Enforces Always-Compact .md
+   dispatch (running + queued + incoming -> .ai-memory/compacted-prompts/, Line 1
+   @[rel-path], full compacted text inline), --new/--pin/--unpin/rp CLI & MCP
+   parity, pinned-first reuse, 7-step skeptical self-verification internally in
+   the executor instance (maxRounds=3), Audit Verdict PASS or FAIL with 4
+   Completion Tables, and local plan archiving.
+ PROMPT_VERSION  = 11.2.0                                (Full V10.5/V6 Parity + Mandatory Always-Compact .md Dispatch + CLI/MCP --new/--pin/--unpin/rp + In-Executor 7-Step Self-Verify; NO Return-to-Sender)
+ > **Prompt Version:** 11.2.0 (Full V10.5/V6 Parity + 7-Part Low-Tier Blueprint Standard & Anti-Thin-Plan Gate + **Mandatory Always-Compact `.md` Dispatch** + `--new`/`--pin`/`--unpin`/Pinned-First Reuse/`agm instance rp` + Weighted First-Class `Task-01..Task-NN`, Continuous Anti-Early-Stop Self-Loop, SQLite Task DB & Cognitive Heatmap, `mbud` Red Alert, 4 Completion Tables, Masked Verification Script, Verbatim Accountability Block + **V11 In-Executor Self-Verification (NO Return-to-Sender):** Actual-Code vs. Task-Assumption Audit, Mandatory Playwright Live UI Visual Inspection & Screenshot Notes, Explicit Coding-Guideline Verification Scorecard [`<=300L` files / `.tsx<=100L`, `<=15L` funcs, simplified `if/else`, zero nested `if`s, positive `is*`/`has*` booleans, leaf error sovereignty], and Cumulative-Context Multi-Round Internal Self-Fix Loops [`2-3+` rounds inside the SAME executor instance, `returnToSenderEnabled: false`])
+ ### 2.3 Mandatory Always-Compact `.md` Dispatch & Conversation Contract (`v11.1.0`)
+ | Aspect | Canonical V11 Always-Compact Mode (MANDATORY on Every Dispatch) |
+ | **Canonical Spec & Plan on Disk** | Full unabridged packet in `02-spec/21-app/<nn>-<slug>/` + `.ai-memory/plans/` (ZERO disk reduction!) |
+ | **Triple-Source Capture & `.md` File** | Copy the **full running prompt + all enqueued prompts + incoming current prompt** -> compact without dropping rules/paths/media -> write `.ai-memory/compacted-prompts/<YYYYMMDD-HHMMSS>-<project-slug>.md` (UNIX LF, via `--write-compact-file` / `isWriteCompactFile: true`) |
+ | **Dispatched Prompt Layout** | **Line 1 verbatim:** `Compacted Prompt File: @[.ai-memory/compacted-prompts/<YYYYMMDD-HHMMSS>-<project-slug>.md]`, followed immediately by the **full compacted running + queued + incoming prompt text inline** (never truncated!) + `returnToSenderEnabled: false` contract |
+ | **Coding Guidelines & Self-Verify Reduction** | **ZERO reduction** — compact compresses narrative repetition while keeping every rule, ban, `V01`–`VNN` gate, and internal self-verify mandate intact |
+ | **Combining Command** | `agm orchestrate compact-combine --write-compact-file` / `agm_compact_combine_prompts` (`isWriteCompactFile: true`) / `agm loop plan-run --combine-all --compact-combine` |
+ #### Conversation Flags, Pinned-First Reuse & `agm instance rp` (`v11.1.0`)
+ - **`--new` (`isNewChat: true`):** Creates a new chat **only** when explicitly passed or when zero chats exist; always names auto-created or `--new` conversations `<folder-slug>-run` (never literal `"project-run"` or `"-run-run"`).
+ - **`--pin` / `--unpin` (`isPin` / `isUnpin`):** Strictly idempotent `annotations/<cid>.pbtxt` (`pinned:true`, preserving `title:`, `last_user_view_time:`, `plan_execute:`); mutually exclusive with each other and `--new` + explicit `--conversation <uuid>` errors cleanly.
+ - **Pinned-First Reuse Ladder (no `--new`):** `Pinned existing root chat -> Active/Latest existing root chat -> Auto-Create <folder-slug>-run (pinned only if --pin)`.
+ - **`agm instance rp` (`running-prompts`, `agm instances rp`):** Live CLI running/queued prompt snapshot; MCP equivalents: `agm_instance_running_prompts` and `agm_pin_conversation` (`lowerCamelCase` JSON).
+ 9. **Low-Tier Blueprint & Anti-Thin-Plan Gate Passed:** Every spec file and wave guide passes the 7-Part Low-Tier Model Blueprint Standard below (zero thin 16L–60L summaries, zero missing BEFORE/AFTER anchors).
+ ### Low-Tier Model Blueprint Standard & Anti-Thin-Plan Gate (MANDATORY PRIMARY GOAL)
+ Making every plan, spec, and wave file detailed enough for **low-tier models** (`Gemini Hydrogen Low`, `Flash`, `Llama`) to execute blindly without guessing is a **PRIMARY GOAL** of planning — NOT optional polish.
+ Every single planned edit across `02-spec/21-app/<nn>-<slug>/` and `.ai-memory/plans/subtasks/<nn>-<slug>/` MUST include ALL 7 fields:
+ 1. **Exact Repo-Relative Path & Verified `file:line` Range:** Verified against current `HEAD` via `gitmap cat` or `gitmap aum search` (zero guessed paths, zero stale line numbers, zero absolute drive paths).
+ 2. **Exact Symbol / Selector / Route / Table Name:** The concrete function, struct, method, CLI flag, MCP tool, SQLite table/column, React component, or CSS selector being modified.
+ 3. **Verbatim `BEFORE` Anchor (3–10 lines):** Exact current lines copied from `HEAD` so the low-tier model can locate the edit target immediately without searching blindly.
+ 4. **Verbatim `AFTER` Replacement (Exact Target Code / Text):** Complete drop-in code or Markdown snippet — NEVER write vague verbs like "update logic", "improve handling", "refactor nicely", or "add tests".
+ 5. **Invariants, Edge Cases & Error Contract:** State what MUST NOT change, boundary checks (`nil`, empty, overflow, dirty-file preservation), and exact error wrapper (`*appfault.AppError`, `AppError`, `useErrorStore`, `record_ignored` + `// Justification:`).
+ 6. **File-Size / Function-Size & Disjoint Owner Guard:** Confirm `<= 300L` files (`.tsx <= 100L`), `<= 15L` functions (`<= 8L` preferred), zero nested `if`s, positive `is*`/`has*` booleans, and single `Owned Files` owner per wave.
+ 7. **One-Command Verification Proof & Expected Output:** Exact command to verify the edit (plus expected exit code `0` and concrete stdout/regex/DOM assertion).
+ #### Anti-Thin-Plan Gate (AUTO-REJECT Before Execution or Dispatch)
+ - A spec or wave execution guide (`01-`..`05-`, `02-waves-execution-guide.md`) that is **under 120 lines** when planning multi-file changes, OR contains **thin `16L–60L` summaries** instead of `BEFORE`/`AFTER` blueprints, is an **AUTO-REJECT DEFECT** — expand it before coding or dispatching.
+ - Any row or step using placeholders (`[N]`, `<TBD>`, `TODO`, `"similar to above"`, `"fix as needed"`, `"update accordingly"`) is an **AUTO-REJECT DEFECT**.
+ - Never compress or delete existing specification details to save tokens. Keep each spec file modular (`120–195L` max per file) by splitting into numbered files rather than summarizing away details.
+ - For UI tasks, include exact viewport sizes (`1440x900`, `390x844`), light/dark tokens, exact CSS transitions/radii, and Playwright assertions.
+ - For bug fixes, include the grounded **4+1 `RCA`** (**What**, **Why**, **How**, **Solution**, **+ What to learn**) citing real `HEAD` lines before writing the fix blueprint.
+ - When dispatching cross-instance (`V9`, `V10`, `V11`), the **disk** spec/wave files MUST pass this Anti-Thin-Plan Gate completely before `--dry-run` or live send; compact mode compresses only the prompt envelope via `@[rel-path]` pointers, NEVER the files on disk.
```
