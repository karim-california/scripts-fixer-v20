# AI Merge Hunk Packet: `03-commit-fix-v2.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ ## 1. Initial State: Inspect & Commit Written Code Immediately (No Waiting)
+ Before you start new task work, inspect the git state — and remember the **Immediate Commit-When-Written Mandate**:
+ - Anytime code is written (by you or another agent/instance), **commit it immediately** — it does NOT have to be perfect, and NEVER hold written code uncommitted waiting for perfection, blocked/OOM tests, or other agents'/instances' WIP to clear.
+ - Multiple agents and multiple instances may commit concurrently and incrementally: stage strictly your own explicit file paths (never run `git add -A` blindly across unrelated WIP owned by another agent). Mark any unverified/blocked tests honestly as `NOT DONE` / `IN_PROGRESS`.
+ - Do NOT stall waiting for a pristine shared working tree when parallel agents/instances are active.
```
