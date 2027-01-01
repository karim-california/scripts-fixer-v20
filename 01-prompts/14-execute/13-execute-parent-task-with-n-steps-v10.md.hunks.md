# AI Merge Hunk Packet: `13-execute-parent-task-with-n-steps-v10.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+   Multi-Round Delta-Plan Loop engine (V10 v10.4.0). Stamps the Origin
+ PROMPT_VERSION  = 10.4.0                                (Full V6 Parity + Deep Code/Playwright UI Visual/Coding-Guideline Verification, CLI/MCP --new/--pin/--unpin/rp Parity & Cumulative Multi-Round Delta Loop)
+ | **Combining with Running/Queued Prompts** | Standard non-cancelling FIFO (`agm loop plan-run` / `agm orchestrate send` / `agm handoff send`) | Use `agm orchestrate compact-combine --write-compact-file` or `agm loop plan-run --combine-all --compact-combine` (Line 1 `Compacted Prompt File: @[<rel-path>]` + full compacted text inline) |
+ #### C. CLI & MCP Conversation Flags, Pinned-First Reuse & `agm instance rp` (`v10.4.0`)
+ - **`--new` (`isNewChat: true`):** Creates a fresh chat **only** when explicitly passed or when zero chats exist for the repo/instance; always names auto-created or `--new` conversations `<folder-slug>-run` (never literal `"project-run"` or `"-run-run"`).
+ - **`--pin` / `--unpin` (`isPin` / `isUnpin`):** Strictly idempotent updates to `annotations/<cid>.pbtxt` (`pinned:true`, preserving `title:`, `last_user_view_time:`, `plan_execute:`); mutually exclusive with each other and `--new` + explicit `--conversation <uuid>` returns a validation error.
+ - **Pinned-First Reuse Ladder (when `--new` is omitted):** `Pinned existing root chat -> Active/Latest existing root chat -> Auto-Create <folder-slug>-run (pinned only if --pin)`.
+ - **`agm instance rp` (`running-prompts`, `agm instances rp`):** Live CLI snapshot of running & queued prompts; MCP equivalents: `agm_instance_running_prompts` and `agm_pin_conversation` (`lowerCamelCase` JSON).
```
