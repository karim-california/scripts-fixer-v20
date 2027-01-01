# AI Merge Hunk Packet: `skill.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ | **Tags, Purge & Multi-Forge** | `gitmap tag <query\|ls\|status\|rm\|purge\|compact-purge\|stats\|protect\|housekeeping\|desktop-sync> [--account <alias>] [--provider git\|gitlab\|github\|azure\|desktop] [--json]` (`gitmap azure ...`, `gitmap gitlab tags\|purge-tags\|compact-purge\|stats\|protect`, MCP `gitmap_tag`) | `gitmap tags` | Instant SemVer tag query, batch-40 remote deletion, orphan history compact, `defer` branch-protection restore, repo MB stats & scoped `--account` credentials |
+ | **Repo Rebuild & Storage Reclaim** | `gitmap repo-rebuild <inspect\|lfs-backup\|extract\|sanitize\|build-orphan\|snapshot-meta\|delete-recreate\|push\|verify\|clean-cache\|run\|status> [--account <alias>] [--project <slug>] [--min-version <v>] [--dry-run] [--json]` (`gitmap gitlab rebuild ...`, MCP `gitmap_repo_rebuild`) | `gitmap rebuild` / `rbr` | LFS-safe 10-stage history reclaim, SSH `git archive` extract, manifest/author sanitization, `git repack -ad` + `fsck`, 3-interlock Forge delete-recreate, live `verify` & `reporebuild.db` resume |
+   - ❌ Bespoke PowerShell/glab/gh/az scripts to query/delete tags, toggle `allow_force_push`, run `/housekeeping`, or inspect remote refs/stats -> ✅ `gitmap tag <query\|status\|rm\|purge\|compact-purge\|stats\|protect\|housekeeping> [--account <alias>] [--provider gitlab\|github\|azure\|git\|desktop] [--json]` (or MCP `gitmap_tag`)
+   - ❌ Multi-GiB full `git clone`, `aria2c -j 12` bursts, `git gc --aggressive`, `git commit-tree` loops, or raw `glab api -X DELETE` for deploy-repo storage reclaim -> ✅ `gitmap repo-rebuild <inspect\|run\|status>` (or MCP `gitmap_repo_rebuild` + `repo_rebuild_runbook`) with `dry_run=true` first and `confirm_delete=<project-slug>` for delete-recreate
```
