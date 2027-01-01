---
name: agm-cross-instance-handoff
description: >-
  Run standalone cross-instance prompt handoffs, output extraction and forwarding,
  and closed-loop Main -> Execute -> Main/Custom Verifier round-trips with full
  flag, lowerCamelCase JSON, Weighted Markdown, and 7-tool MCP parity (`agm handoff`,
  `agm ho`, `agm_handoff_*`), plus automatic deploy-time MCP and skill self-sync.
---

# AGM Cross-Instance Handoff (`agm-cross-instance-handoff`)

Use `agm handoff` (alias `agm ho`) when agents need direct A->B messaging, transcript output extraction and forwarding, or a bounded `Main -> Execute -> Main/Custom Verifier` round-trip without stitching multiple `orchestrate`, `loop`, and `pev` commands together.

## 1. When to Use `agm handoff` vs `agm pev` vs `agm loop`

| Workflow | Best Fit | Key Behavior |
| :--- | :--- | :--- |
| `agm handoff` (`ho`) | Direct A->B send, pull-output & forward, or `Main -> Execute -> Main/Custom Verifier` round-trip | Standalone `handoff_runs.db`, unified flag + JSON + Weighted Markdown parity, bounded `maxRounds` bounce-back |
| `agm pev` | Single structured `Plan -> Execute -> Verify` pipeline with wait-owner credit optimization | Explicit stage progression (`pev_roundtrip.rs`), `returnToInstanceId`, `maxRounds`, `isNotifyPlannerOnComplete`, `--wait-owner executor|daemon` |
| `agm loop` | Multi-wave autonomous planner supervision with plan backups, history intel, lock traces & redesign deltas | Full supervisor state machine, `VerifyGate` routing to `--verifier`/`--return-to` (default planner), `LoopBackOnFail` bounce-back |

Cross-references:
- `.agents/skills/agm-orchestrator-mcp-cli/skill.md`
- `.agents/skills/agm-pev-pipeline/skill.md`
- `.agents/skills/agm-loop-planner-supervisor/skill.md`

## 2. Copy-Paste Flag Mode Examples

All commands use strictly repo-relative paths and never cancel active running prompts.

```bash
# 1. Direct send (A -> B)
agm handoff send --from 3-1881 --to default-copy-5514 --repo . --instruction-file 02-spec/task/03-ai-instruction.md --format md --dry-run

# 2. Pull output from instance A (strips raw <<<LOOP_VERDICT_JSON>>>)
agm handoff pull-output --from 3-1881 --repo . --extract instruction --format md --json

# 3. Extract plan/instruction from A and forward to B (optionally plan first)
agm handoff plan-and-send --from 3-1881 --to default-copy-5514 --repo . --return-to 3-1881 --extract instruction --plan-first --format md --json

# 4. Closed-loop round-trip: Main -> Execute -> Main (or custom --return-to verifier)
agm handoff roundtrip --from 3-1881 --to default-copy-5514 --return-to 3-1881 --repo . --instruction-file 02-spec/task/03-ai-instruction.md --max-rounds 3 --format md --json

# 5. Inspect status, wait, complete (Way 1 push), and list history
agm handoff status <handoffId> --format md --json
agm handoff wait <handoffId> --poll-secs 15 --timeout-secs 1800 --format md --json
agm handoff complete <handoffId> --status passed --summary "Verified on current HEAD" --format md --json
agm handoff history --repo . --limit 20 --format md --json
```

Use the short alias `agm ho` identically in place of `agm handoff`.

## 3. Copy-Paste JSON Mode Examples (Flag-Over-JSON Precedence)

Every `agm handoff` verb accepts `--json-input '<json>'`, `--json-file <path>`, or `--stdin-json` alongside `--format md|json`. Explicit CLI flags always override matching fields from JSON input.

```bash
# Inline JSON input
agm handoff roundtrip --json-input '{"fromInstanceId":"3-1881","toInstanceId":"default-copy-5514","returnToInstanceId":"3-1881","repoPath":".","instructionFile":"02-spec/task/03-ai-instruction.md","promptText":"Execute task and report verification gaps","extractMode":"instruction","isRunPlanFirst":false,"isVerifyEnabled":true,"maxRounds":3,"dispatchPolicy":"fifo","outputFormat":"md"}' --json

# JSON file with CLI override (--return-to and --max-rounds override JSON values)
agm handoff roundtrip --json-file .ai-memory/handoff-request.json --return-to custom-verifier-01 --max-rounds 2 --format json

# Stdin JSON pipe (output as Weighted Markdown)
cat .ai-memory/handoff-request.json | agm handoff send --stdin-json --format md
```

All JSON payloads and responses use strict `lowerCamelCase` (`CliEnvelope` when `--json` or `--format json` is passed). Legacy `snake_case` input keys are accepted as aliases.

## 4. 7 MCP Tools (`agm_handoff_*`)

| MCP Tool | Purpose |
| :--- | :--- |
| `agm_handoff_send` | Dispatch a direct cross-instance handoff prompt (`fromInstanceId -> toInstanceId`) |
| `agm_handoff_pull_output` | Extract `instruction`, `plan`, `verdict`, or `full` output from an instance transcript |
| `agm_handoff_plan_and_send` | Optionally plan first, extract output from source instance, and forward to target instance |
| `agm_handoff_roundtrip` | Execute bounded `Main -> Execute -> Main/Custom Verifier` round-trip with `maxRounds` loop-back |
| `agm_handoff_status` | Read persisted handoff state and hop timeline (`handoff_runs.db`) |
| `agm_handoff_complete` | Record explicit completion (`passed | continue | failed`) and advance/notify waiters |
| `agm_handoff_help` | Return schema, flag/JSON parity contract, and supported modes |

All 7 tools obey the strict `lowerCamelCase` JSON contract (`fromInstanceId`, `toInstanceId`, `returnToInstanceId`, `repoPath`, `instructionFile`, `promptText`, `extractMode`, `isRunPlanFirst`, `isVerifyEnabled`, `maxRounds`, `dispatchPolicy`, `outputFormat`, `markdownSummary`).

## 5. Weighted Markdown Output Rule

When rendering human output (`--format md`, or `markdownSummary` in JSON responses):
- Start with `## Handoff Verdict — <STATUS>` (canonical statuses: `PASS`, `READY_FOR_PLANNER_AUDIT`, `CONTINUE`, `FAIL`).
- Include the Hop Timeline table: `| Round | Hop | From | To | Status | Summary |`.
- Embed machine metadata strictly inside a hidden HTML comment: `<!-- agm:loop-verdict-json ... -->`.
- Forbidden output: NEVER emit visible raw `<<<LOOP_VERDICT_JSON>>>` blocks.

## 6. Automatic Deploy-Time MCP & Skill Self-Sync

- Every local `agm deploy` run automatically executes a **non-fatal** post-swap hook (`local_deploy_mcp_sync.rs`) after atomic binary replacement and CLI sync succeed.
- It calls `install_mcp_all_clients` with `isAllTargets: true`, `isAllInstances: true`, and `isOnlyExisting: true` (never creating bogus config directories for uninstalled AI clients) pointing at the freshly installed `agm` binary.
- It copies existing canonical AGM skills from `.agents/skills/<slug>/skill.md` into `<app_data_dir>/skills/<slug>/skill.md` for all 4 core skills: `agm-cross-instance-handoff`, `agm-loop-planner-supervisor`, `agm-pev-pipeline`, and `agm-orchestrator-mcp-cli`.
- Any locked config or unwritable skill directory is captured in `mcpSync.warnings` without failing binary deployment.
- Pass `--skip-mcp-sync` to `agm deploy current` to opt out when needed.
