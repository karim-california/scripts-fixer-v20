# AI Merge Hunk Packet: `02-git-and-commits.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ ## Waiting to Commit Until Code Is Perfect or Tests/Other WIP Clear — TOTAL BAN
+ 🔴 **NEVER leave written code uncommitted waiting for perfection, blocked/deferred tests, or other agents'/instances' WIP to clear.**
+ - ❌ Holding written code uncommitted because other plans/agents/instances have dirty or pre-staged WIP in the repo.
+ - ❌ Skipping commits because a test is blocked by OOM/environment or because the code is not yet polished to perfection.
+ - ❌ Running `git add -A` blindly across unrelated WIP owned by parallel agents or instances.
+ - ✅ Anytime code is written, commit it immediately using explicit path staging (only your task's files, preserving any unrelated WIP untouched). Multiple agents and multiple instances may commit independently and incrementally.
+ - ✅ Code does not have to be perfect on commit — document unverified or environment-blocked tests honestly (`NOT DONE` / `IN_PROGRESS` with blocker/run ID; never mark unrun tests `DONE`) and push promptly.
```
