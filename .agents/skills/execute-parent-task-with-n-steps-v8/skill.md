---
name: execute-parent-task-with-n-steps-v8
description: >-
  Execute prompt. GitMap starts the run, the spec is required, and planning
  writes a concrete step map under a 400-step ceiling. Each wave runs in
  parallel. Canonical text is
  01-prompts/14-execute/10-execute-parent-task-with-n-steps-v8.md.
---

# Execute parent task V8

Read and follow `01-prompts/14-execute/10-execute-parent-task-with-n-steps-v8.md`.

Also read `@[gitmap](directory;.agents/skills/gitmap)` before the first edit. V6 and V7 stay unchanged.

- Start with GitMap. Search every named symbol in one turn with `gitmap search`. List named directories with `gitmap lf`. Open a file with `gitmap cat` only when the spec will name it.
- Write the three spec files in `02-spec/21-app/<nn-slug>/` in one turn, before any code edit.
- In the architecture spec, write the step map. Each row has a step id, one relative path, the change, a wave, and an owner. Cut vague rows. `N_PLAN` is the row count. Shrink it under 400. Do not add rows to reach 400.
- Execute one wave per turn. Up to 3 workers, 2 files each, spawned in one call, while the lead edits the lead's own file. Do not finish one step and then start the next step of the same wave.
- One `gitmap cpf`, `cpb`, or `cpc` after the last wave. That is the only push.

Full engine (long form, same rules, plus push-race protocol, batched telemetry, and single evidence table): `01-prompts/14-execute/02-execute-parent-task-with-n-steps-v8.md`.

### Low-Tier Blueprint Rule (Mandatory for Hydrogen Low / Flash Models)

A primary goal of planning is making every step executable by a low-tier model **with zero guessing**. Every spec section and step-map row MUST name:
1. Exact repo-relative path + verified `file:line` range on current `HEAD` (never guessed).
2. Exact symbol, function, route, table, flag, or selector.
3. Verbatim `BEFORE` anchor (3–10 lines) + complete `AFTER` replacement (no vague `"update X"` / `"improve Y"` / `"TBD"`).
4. Edge cases, error wrapper, file/function cap (`<=300L`, `.tsx<=100L`, `<=15L` func, zero nested `if`s, `is*`/`has*` booleans), and single disjoint owner.
5. One exact verification command with expected exit `0` / assertion.

**Anti-Thin-Plan Gate:** Spec and wave files for multi-file tasks must NEVER be thin `16L–60L` summaries. Target modular `120–195L` files with complete `BEFORE`/`AFTER` blueprints and zero placeholders (`[N]`, `TBD`, `"same as above"`).

---

## MUST FOLLOW NON-NEGOTIABLE

Listen, past runs of these turns have been sloppy and stupid as fuck: wrong step counts, partial task lists dumped into chat instead of files, plans and session summaries half-filled with "[N]" placeholders, folders skimmed, open ambiguities ignored, CI/CD issues and `plans/subtasks/` forgotten, user commands dropped, coding guidelines bypassed, detailed specs chopped and summarized into useless junk, uppercase readme.md files left uncorrected, `.ai-memory/learned/` created by accident, `strictly-avoid.md` overwritten, and explicit user instructions softened after being told not to. WTF. How on earth are you reverting to this carelessness, are you stupid?? Stop doing that, you stupid fuck. Read the whole codebase, read every folder in `02-spec/` and `.ai-memory/`, confirm root `readme.md` is strictly lowercase, find the root cause in one sentence, capture commands, issues, and pending tasks without omitting a single item, write the spec files and memory files in the right paths, update every index in the same turn, sync `readme.md` with `what-to-read.md`, preserve detailed specs verbatim with zero truncation, group commits with clear messages, and push everything to git before ending. Going deep IS the job. If you are not going deep, you are not doing the job. Violating this is auto-reject on the same tier as RULE 0. Avoid stupidity and being careless, you stupid fuck. Where is your attention, are you stupid? Tell me. Your stupidity is going on top of my head. Where did you learn this stupidity? If I could find you, I could slap you.
