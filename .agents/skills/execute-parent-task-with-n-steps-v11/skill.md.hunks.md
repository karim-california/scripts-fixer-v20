# AI Merge Hunk Packet: `skill.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+   Plan-Dispatch and Executor Self-Verify 800-step engine (V11 v11.1.0) without
+   return-to-sender cross-instance bounce-back. Enforces Always-Compact .md
+   dispatch (running + queued + incoming -> .ai-memory/compacted-prompts/, Line 1
+   @[rel-path], full compacted text inline), --new/--pin/--unpin/rp CLI & MCP
+   parity, pinned-first reuse, 7-step skeptical self-verification internally in
+   the executor instance (maxRounds=3), Audit Verdict PASS or FAIL with 4
+   Completion Tables, and local plan archiving.
+ # Execute Parent Task V11 (`v11.1.0`) — Always-Compact `.md` Dispatch + CLI/MCP `--new`/`--pin`/`--unpin`/`rp` + In-Executor 7-Step Self-Verification (NO Return-to-Sender)
+ # 2. Mandatory V11 Always-Compact .md Dispatch (running + queued + incoming -> .ai-memory/compacted-prompts/<ts>-<slug>.md, Line 1 @[rel-path], full text inline)
+   --write-compact-file \
+ # Optional conversation flags: --new (<folder-slug>-run, never "project-run"), --pin / --unpin (idempotent annotations/<cid>.pbtxt)
+ # Reuse ladder without --new: Pinned root chat -> Active/Latest root chat -> Auto-Create <folder-slug>-run
+ # Live running/queued snapshot: agm instance rp [<instance>] --json | MCP: agm_instance_running_prompts, agm_pin_conversation, isWriteCompactFile: true
+   --conv-mode reuse_latest --dispatch-policy fifo --combine-all --compact-combine --rounds 3 --dry-run --json
```
