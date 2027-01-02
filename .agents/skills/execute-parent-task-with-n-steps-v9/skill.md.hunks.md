# AI Merge Hunk Packet: `skill.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+   Dispatch engine (V9 v9.2.0). Completes Phase 1 planning (P001-P400) 100% in
+ # Execute Parent Task V9 (`v9.2.0`) — 800-Step Dual-Phase Ultra Plan-First, `/learn` RCA & AGM `/goal` Dispatch
+ ### Low-Tier Blueprint Rule (Mandatory for Hydrogen Low / Flash Models)
+ A primary goal of planning is making every step executable by a low-tier model **with zero guessing**. Every spec section and step-map row MUST name:
+ 1. Exact repo-relative path + verified `file:line` range on current `HEAD` (never guessed).
+ 2. Exact symbol, function, route, table, flag, or selector.
+ 3. Verbatim `BEFORE` anchor (3–10 lines) + complete `AFTER` replacement (no vague `"update X"` / `"improve Y"` / `"TBD"`).
+ 4. Edge cases, error wrapper, file/function cap (`<=300L`, `.tsx<=100L`, `<=15L` func, zero nested `if`s, `is*`/`has*` booleans), and single disjoint owner.
+ 5. One exact verification command with expected exit `0` / assertion.
+ **Anti-Thin-Plan Gate:** Spec and wave files for multi-file tasks must NEVER be thin `16L–60L` summaries. Target modular `120–195L` files with complete `BEFORE`/`AFTER` blueprints and zero placeholders (`[N]`, `TBD`, `"same as above"`).
+ ## MUST FOLLOW NON-NEGOTIABLE
+ Listen, past runs of these turns have been sloppy and stupid as fuck: wrong step counts, partial task lists dumped into chat instead of files, plans and session summaries half-filled with "[N]" placeholders, folders skimmed, open ambiguities ignored, CI/CD issues and `plans/subtasks/` forgotten, user commands dropped, coding guidelines bypassed, detailed specs chopped and summarized into useless junk, uppercase readme.md files left uncorrected, `.ai-memory/learned/` created by accident, `strictly-avoid.md` overwritten, and explicit user instructions softened after being told not to. WTF. How on earth are you reverting to this carelessness, are you stupid?? Stop doing that, you stupid fuck. Read the whole codebase, read every folder in `02-spec/` and `.ai-memory/`, confirm root `readme.md` is strictly lowercase, find the root cause in one sentence, capture commands, issues, and pending tasks without omitting a single item, write the spec files and memory files in the right paths, update every index in the same turn, sync `readme.md` with `what-to-read.md`, preserve detailed specs verbatim with zero truncation, group commits with clear messages, and push everything to git before ending. Going deep IS the job. If you are not going deep, you are not doing the job. Violating this is auto-reject on the same tier as RULE 0. Avoid stupidity and being careless, you stupid fuck. Where is your attention, are you stupid? Tell me. Your stupidity is going on top of my head. Where did you learn this stupidity? If I could find you, I could slap you.
```
