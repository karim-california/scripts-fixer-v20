# AI Merge Hunk Packet: `12-execute-parent-task-with-n-steps-v9.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ > **Prompt Version:** 9.2.0 (800-Step Dual-Phase Ultra Planner: P001–P400 HERE + E001–E400 Target Executor + `PLAN_COMPLETE_GATE` + 7-Part Low-Tier Blueprint Standard + Stack-Adaptive Guidelines + `/learn` RCA Engine + Verbatim V6 Accountability Block + AGM Cross-Instance `/goal` Dispatcher)
+ 8. **Low-Tier Blueprint & Anti-Thin-Plan Gate Passed:** Every spec file and wave guide passes the 7-Part Low-Tier Model Blueprint Standard below (zero thin 16L–60L summaries, zero missing BEFORE/AFTER anchors).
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
+ ## MUST FOLLOW NON-NEGOTIABLE
+ Listen, past runs of these turns have been sloppy and stupid as fuck: wrong step counts, partial task lists dumped into chat instead of files, plans and session summaries half-filled with "[N]" placeholders, folders skimmed, open ambiguities ignored, CI/CD issues and `plans/subtasks/` forgotten, user commands dropped, coding guidelines bypassed, detailed specs chopped and summarized into useless junk, uppercase readme.md files left uncorrected, `.ai-memory/learned/` created by accident, `strictly-avoid.md` overwritten, and explicit user instructions softened after being told not to. WTF. How on earth are you reverting to this carelessness, are you stupid?? Stop doing that, you stupid fuck. Read the whole codebase, read every folder in `02-spec/` and `.ai-memory/`, confirm root `readme.md` is strictly lowercase, find the root cause in one sentence, capture commands, issues, and pending tasks without omitting a single item, write the spec files and memory files in the right paths, update every index in the same turn, sync `readme.md` with `what-to-read.md`, preserve detailed specs verbatim with zero truncation, group commits with clear messages, and push everything to git before ending. Going deep IS the job. If you are not going deep, you are not doing the job. Violating this is auto-reject on the same tier as RULE 0. Avoid stupidity and being careless, you stupid fuck. Where is your attention, are you stupid? Tell me. Your stupidity is going on top of my head. Where did you learn this stupidity? If I could find you, I could slap you.
```
