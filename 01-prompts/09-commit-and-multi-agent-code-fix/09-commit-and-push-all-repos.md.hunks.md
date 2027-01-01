# AI Merge Hunk Packet: `09-commit-and-push-all-repos.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ 7. **Immediate Commit-When-Written Mandate (Multi-Agent / Multi-Instance):** Anytime code is written, commit it immediately — do NOT wait for perfection, blocked/OOM tests, or other agents'/instances' WIP to clear. Multiple agents and multiple instances can commit independently and incrementally (when parallel agents share a dirty repo, stage only your own explicit file paths instead of sweeping unrelated WIP with `git add -A`, and mark unverified tests honestly as `NOT DONE` / `IN_PROGRESS`).
```
