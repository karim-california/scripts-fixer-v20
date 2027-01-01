# AI Merge Hunk Packet: `skill.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ | ❌ `gh auth login` interactive prompts or plaintext `.env` files | ✅ `gitmap login --web`, `gitmap login --status`, `gitmap login --token <PAT>`, `gitmap +login`, `gitmap +login repair` | Token validated via GitHub API before writing; probe-first conditional `GH_TOKEN` scrub keeps valid/offline tokens untouched; multi-provider hub supports GitHub, GitLab, Azure, Bitbucket, Gitea & Custom. |
+ | ❌ Raw `git ls-remote --tags`, `glab api .../protected_branches`, `glab api .../housekeeping -f task=gc`, custom PowerShell tag-purge scripts, or manual GitHub/Azure tag deletion loops | ✅ `gitmap tag <query\|ls\|status\|rm\|purge\|compact-purge\|stats\|protect\|housekeeping\|desktop-sync> [--account <alias>] [--provider auto\|git\|gitlab\|github\|azure\|desktop]` (`gitmap azure ...`, `gitmap gitlab tags\|purge-tags\|compact-purge\|stats\|protect`, MCP `gitmap_tag`) | Unified pure-Go SemVer tag query/classification, batch-40 tag deletion, clean orphan history compaction, `defer`-guaranteed branch relock, safe GitLab `/housekeeping` (auto 400 fallback), storage MB telemetry, Desktop sync, and scoped RSA-4096 `--account` selection. |
+ | ❌ Full `git clone` of multi-GiB binary deploy repo | ✅ `gitmap repo-rebuild inspect\|extract` (SSH `git archive --remote`) | Avoids `> 2m` clone hangs and HTTP `429` bursts. |
+ | ❌ `aria2c -j 12` bursts against GitLab raw files | ✅ `gitmap repo-rebuild lfs-backup\|extract` | Bounded concurrency (`--concurrency 4`) + `Retry-After` backoff + SHA-256 verification. |
+ | ❌ `git gc --aggressive` on incompressible `.7z`/binary packs | ✅ `gitmap repo-rebuild build-orphan` (`git repack -ad`) | Single pack in seconds without `> 5m` CPU stalls. |
+ | ❌ Ad-hoc `git commit-tree` orphan scripts | ✅ `gitmap repo-rebuild build-orphan --author-name ...` | Preserves dates, exact tags, LFS store & `git fsck --full`. |
+ | ❌ Raw `glab api -X DELETE projects/...` + manual recreate | ✅ `gitmap repo-rebuild delete-recreate --execute --confirm-delete <slug>` | 3 safety interlocks, HTTP `404` polling, metadata & LFS restore. |
+ # Parallel Multi-Query Batch AUM Search (Plan 573)
+ # Replaces chained `gitmap aum search ...; echo "---TRACK---"; gitmap aum search ...` calls.
+ # Runs concurrently in one process with single-flight directory walk caching and ---LABEL--- grouping.
+ gitmap aum batch "BE::caliper-pitch-t110@BE" "SCRIPTS_TRACK::caliper-pitch-t110@scripts" "SRC_TRACK::caliper-pitch-t110@src" "EXISTING_ENUMS::class VisionTool@BE" "EXISTING_ENUMS::ToolCodeType@BE" "EXISTING_ENUMS::ToolCodeType@src"
+ gitmap msearch --pattern "caliper-pitch-t110" --dirs "BE,scripts,src" --json
+ # MCP tool: gitmap_aum_batch (accepts queries JSON array or newline/semicolon-separated specs, or pattern + dirs)
+ # Standalone Multi-Instance Orchestration & Loop Runtime (Plan 582)
+ # Pure-Go direct CDP + SQLite + transcript harvester (zero AGM runtime dependency).
+ gitmap orchestrate ls --project gitmap --json
+ gitmap orchestrate status --project gitmap --json
+ gitmap orchestrate enqueue --project gitmap --instance exec-i --stage execute --prompt "Next wave" [--dry-run] --json
+ gitmap orchestrate instances --json
+ gitmap orchestrate send --instance exec-i --new-chat --wait --prompt "Audit cli/cmdloop"
+ gitmap orchestrate relay --from-instance plan-i --to-instance exec-i --stage-role execute --new-chat --wait
+ gitmap orchestrate chain --prompt "Audit" --stage "scan:p1:Scan repo" --stage "fix:e1:{{prev_output}}"
+ gitmap orchestrate run --plan-instance p1 --execute-instance e1 --verify-instance v1 --blueprint --replan-on-fail --prompt "Ship feature"
+ gitmap orchestrate pause|stop|cancel|resume|watch --session <id>
+ gitmap loop ls --json
+ gitmap loop instances --json
+ gitmap loop run|step|resume|watch <workflowId> [--detach] [--auto-launch] [--from-start]
+ gitmap loop start <workflowId> --wait|--detach
+ gitmap loop retry <workflowId> --from-start
+ # MCP tools: 41 gitmap_loop_* + 16 gitmap_orch_* (57 total); see gitmap-loop-and-orchestration skill.
+ # Multi-Account +login, RSA-4096 Token Vault, OpenTofu/Terraform & Repo Governance (Plan 583 / Plan 588)
+ gitmap +login add --alias work --provider github --email work@example.com --token-stdin
+ gitmap +login ls --json
+ gitmap +login show --repo . --json
+ gitmap +login ssh gen work --json
+ gitmap +login token meta work --json
+ gitmap +login bind work --auth-mode ssh
+ gitmap +login repair --json
+ gitmap clone https://github.com/acme/repo.git --login work
+ gitmap tf detect --json
+ gitmap tf discover --dir infra --json
+ gitmap tf run --dir infra --dry-run --json
+ gitmap tf apply --dir infra --confirm-apply
+ gitmap repo category set client --repo . --login work
+ gitmap repo category check --repo . --op push_main --json
+ gitmap jira auth-tick --dry-run --json
+ gitmap jira revisions PROJ-101 --json
+ gitmap jira compare PROJ-101 --json
+ gitmap schedule all --json
+ gitmap schedule os-status --dry-run --json
+ # Scheduled SSH Deploy, Pull-All Login Tracking, Repo SSH Switch & Replace-User
+ gitmap ssh redeploy status --json
+ gitmap ssh redeploy schedule --every 12h --targets all --os-install --json
+ gitmap ssh redeploy tick --force --dry-run --json
+ gitmap ssh config set redeployInterval 12h --json
+ gitmap ssh switch-repos --dry-run --json
+ gitmap ssh switch-repos --try-each --apply
+ gitmap pull-all --to-ssh --verify-ssh
+ gitmap pull-all --fix-login-first
+ gitmap replace-user <old-user> <new-user> --roots . --include-git-remotes --include-sqlite --dry-run --json
+ gitmap change-user <old-user> <new-user> --roots . --include-git-remotes --apply
+ # MCP tools: gitmap_login_profiles, gitmap_repo_category, gitmap_tf, gitmap_pull, gitmap_ssh, gitmap_change_user, gitmap_deploy
+ # Multi-Forge Tag Query, Batched Purge, Orphan Compact & Scoped Credentials (Plan 589)
+ # Works across GitLab, GitHub, Azure DevOps, Raw Git, Bitbucket, Gitea & GitHub Desktop with `--account <alias>`.
+ gitmap tag query --account rup-gl --keep-last 10 --json
+ gitmap tag status --provider gitlab --project rup-gitlab/deploy-antigravity-manager --json
+ gitmap tag rm v5.100.0 v5.101.0 --provider azure --account work-ado --project myorg/myproj/myrepo --yes
+ gitmap tag purge --before v5.250.0 --purge v5.261.0 --batch-size 40 --dry-run --json
+ gitmap tag compact-purge --account rup-gl --project rup-gitlab/deploy-antigravity-manager --keep-from v5.250.1 --purge v5.261.0 --orphan --retag-kept --batch-size 40 --yes --json
+ gitmap gitlab stats --account rup-gl --project rup-gitlab/deploy-antigravity-manager --json
+ gitmap gitlab protect --account rup-gl --project rup-gitlab/deploy-antigravity-manager --lock --json
+ gitmap gitlab housekeeping --account rup-gl --project rup-gitlab/deploy-antigravity-manager --json
+ gitmap azure tags --account work-ado --project myorg/myproj/myrepo --json
+ gitmap tag desktop-sync --repo . --account personal-gh
+ # MCP tool: gitmap_tag (actions: query|list|status|rm|purge|compact-purge|stats|protect|housekeeping|desktop-sync)
+ 33. **SSH Transport Propagation, Non-Interactive GCM Guard & Single-Binary Doctor (`Plan 591` / `RCA-91`):**
+ - **`gitmap pa --ssh` Automatic `--to-ssh` Propagation:** Running `gitmap pa --ssh` automatically forwards `--to-ssh` across both local and remote fleet pulls without re-entering fleet recursion, converting plain HTTPS remotes cleanly to SSH while preserving PAT-embedded URLs and repo-local `core.sshCommand`. Pass `gitmap pa --ssh --https` to explicitly opt out.
+ - **Non-Interactive GCM Popup Suppression (`BuildSafeGitEnvWithBase`):** All network Git commands and `git credential fill` probes enforce `GIT_CONFIG_COUNT=1` (`credential.interactive=never`), `GCM_INTERACTIVE=never`, `GCM_MODAL_PROMPT=false`, `GCM_GUI_PROMPT=false`, `GIT_TERMINAL_PROMPT=0`, `SSH_ASKPASS_REQUIRE=never`, and `GCM_NO_PERSIST=1` (never setting `GCM_CREDENTIAL_STORE=cache` on Windows per `RCA-58`), preventing blocking Windows `git-credential-manager.exe` ("Connect to GitHub") modals.
+ - **Single-Binary `gitmap doctor` & Safe Swap (`DEL-02` / `Plan 577`):** `gitmap doctor` runs the live `binaries` check (`FindDuplicateGitmapBinaries`) to flag shadow `gitmap` binaries on `PATH` outside canonical `%LOCALAPPDATA%\gitmap-cli\gitmap.exe` (Windows) / `~/.local/bin/gitmap` (POSIX), and `gitmap swap-binary` writes per-ID logs (`gitmap-swap-<id>.log`) and verifies target SHA-256 with automatic `.old`/`.bak` rollback on mismatch.
+ # Fleet SSH pull with automatic --to-ssh propagation (opt out with --https)
+ gitmap pa --ssh
+ gitmap pa --ssh --https
+ # Deploy mesh keys + verified whitespace-free GitHub url.insteadOf (preview / opt-out)
+ gitmap ssh deploy-keys --dry-run --json
+ gitmap ssh deploy-keys --skip-insteadof
+ # Single-binary PATH health verification
+ gitmap doctor
```
