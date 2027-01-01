# AI Merge Hunk Packet: `10-anti-pattern-replacements.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ # Safe image asset inspection: renders structured terminal palette cards (dimensions, size, status) instead of binary noise
+ | Subtask / plan inventory | `gitmap ps "Get-ChildItem .ai-memory/plans"` | `gitmap agent subtask ls [task-id]`<br>`gitmap plans` | Queries SQLite task registry directly; outputs formatted terminal palette status cards. |
```
