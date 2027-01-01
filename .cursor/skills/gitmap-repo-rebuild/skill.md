---
name: gitmap-repo-rebuild
description: >-
  LFS-safe 10-stage repository history rebuild, manifest and author
  sanitization, resumable SQLite Split-DB checkpoints, and atomic Forge
  delete-and-recreate via gitmap repo-rebuild CLI and gitmap_repo_rebuild MCP.
---

# GitMap Repo Rebuild & LFS-Safe Storage Reclaim (`gitmap repo-rebuild`)

## 1. When to Activate
Activate immediately whenever the user or task involves:
- Multi-GiB deploy repositories (`storage_mb >= 500`) where Gitaly / GitHub did not reclaim pack space after tag deletions (`gitmap tag purge` / `compact-purge`).
- Accidental removal of a kept tag, corrupted binary chunks, or mixed personal commit authors that must be rewritten to a single bot identity (`GitMap Bot`).
- Preserving 100% of Git LFS objects across an orphan history rewrite (`lfs-objects/` SHA-256 + byte verification).
- Recreating a bloated GitLab or GitHub project cleanly (`permanently_remove=true` for GitLab groups, `initialize_with_readme=false`).

## 2. Decision Boundary (`Plan 589` vs `Plan 590`)
- Use `gitmap tag` (`rm`, `purge`, `compact-purge`) when the repository stays intact and you only need fast SemVer tag querying/pruning or orphan branch push.
- Use `gitmap repo-rebuild` (`rebuild`, `rbr`, MCP `gitmap_repo_rebuild`) when historical packs bloat storage (`>= 500 MB`), `>= 50%` tags are dropped, commit authors must be rewritten chronologically, manifests (`binary-info.json`, `release-videos.json`) need sanitization, or atomic Forge delete-and-recreate is required.

## 3. All 12 CLI Subcommands
| Subcommand | Aliases | Purpose |
| :--- | :--- | :--- |
| `inspect` | `audit`, `plan` | Read-only `ls-remote`, Forge metadata/stats, `.gitattributes` LFS patterns, commit authors, kept/dropped tags, mode recommendation |
| `lfs-backup` | `lfs-mirror` | Concurrent (`--concurrency 4`) download + `429` backoff + SHA-256 & byte-size gate for 100% of kept-tag LFS OIDs |
| `extract` | `fetch-tags` | SSH `git archive --remote` default (`blobless-clone` / `http-api` fallbacks) -> `<stage>/tags/<tag>.tar.gz` |
| `sanitize` | — | `--prune-dir-prefix`, `--strip-globs`, `--manifest-json` (`--drop-stale-platforms`), `--videos-json` |
| `build-orphan` | `build` | Ascending chronological `write-tree` + `commit-tree` chain, bot author, preserved dates, `git repack -ad`, `git fsck --full` |
| `snapshot-meta` | `meta` | Capture Forge ID, visibility, `namespace_kind`, LFS flag, topics, protected branches, scrubbed webhooks & deploy-key titles |
| `delete-recreate` | `recreate-forge` | Enforces 3 safety interlocks, deletes project (`permanently_remove=true` if group), polls HTTP `404`, recreates (`initialize_with_readme=false`) |
| `push` | — | Force-pushes branch & kept tags, runs `git lfs push --all origin`, restores `allow_force_push=false` |
| `verify` | — | Checks live `ls-remote` refs, author identity, forbidden tag `404`, kept manifest `200`, storage reclaim % delta |
| `clean-cache` | — | Requires passing `verify` in `data/reporebuild.db` (or `--force`) before removing stale deploy clones & staging |
| `run` | `auto`, `pipeline` | Chains stages `1..10`; defaults to `--dry-run=true` stopping safely before `delete-recreate`; supports `--resume <run-id>` |
| `status` | `history` | Lists `RebuildRun` / `RebuildStepCheckpoint` history, reclaimed MB, and exact `--resume <run-id>` command |

## 4. Copy-Paste CLI & MCP Examples
```bash
gitmap repo-rebuild inspect --account rup-gl --project rup-gitlab/deploy-antigravity-manager --min-version v5.250.1 --exclude-tags v5.261.0 --json
gitmap repo-rebuild run --account rup-gl --project rup-gitlab/deploy-antigravity-manager --min-version v5.250.1 --exclude-tags v5.261.0 --prune-dir-prefix releases/ --manifest-json binary-info.json --drop-stale-platforms --author-name "GitMap Bot" --author-email "bot@example.com" --dry-run --json
gitmap repo-rebuild run --project rup-gitlab/deploy-antigravity-manager --resume rb-1700000000 --execute --confirm-delete rup-gitlab/deploy-antigravity-manager --json
gitmap gitlab rebuild inspect --account rup-gl --project rup-gitlab/deploy-antigravity-manager --json
```

```json
{"name": "gitmap_repo_rebuild", "arguments": {"action": "inspect", "account": "rup-gl", "project": "rup-gitlab/deploy-antigravity-manager", "min_version": "v5.250.1", "json": "true"}}
{"name": "gitmap_repo_rebuild", "arguments": {"action": "run", "mode": "delete-recreate", "project": "rup-gitlab/deploy-antigravity-manager", "min_version": "v5.250.1", "exclude_tags": "v5.261.0", "dry_run": "true", "json": "true"}}
{"name": "gitmap_repo_rebuild", "arguments": {"action": "run", "mode": "delete-recreate", "project": "rup-gitlab/deploy-antigravity-manager", "run_id": "<run_id>", "execute": "true", "confirm_delete": "rup-gitlab/deploy-antigravity-manager", "json": "true"}}
```

## 5. Mandatory Safety Interlocks & Known Gotchas
- **NEVER run `git gc --aggressive`** on incompressible binary `.7z`/archive packs — `build-orphan` uses `git repack -ad` in seconds.
- **Avoid HTTP `429` bursts** — `extract` defaults to SSH `git archive --remote`, and `lfs-backup` uses bounded worker concurrency + `Retry-After` backoff.
- **GitLab group soft-delete trap** — Group projects stay `marked_for_deletion_on` unless `permanently_remove=true` is passed; `delete-recreate` detects `namespace_kind == "group"`, warns explicitly, sets `permanently_remove=true`, and polls `GET /projects/:oldId` until HTTP `404`.
- **`initialize_with_readme=false`** — Recreation always suppresses empty README creation so the pushed orphan history retains exact commit roots and tags.
- **3 Pre-Delete Interlocks** — `delete-recreate` hard-blocks (`E_REBUILD_CONFIRM_REQUIRED`, `E_REBUILD_FSCK_FAILED`, `E_REBUILD_LFS_INCOMPLETE`) unless `git fsck --full` passes with exact kept tag count, `lfs-manifest.json` shows `0` missing and `0` corrupt OIDs, AND `--execute` + `--confirm-delete <exact-project-slug>` are supplied.
