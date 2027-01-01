---
description: Enforces LFS-safe repository history rebuild, storage reclaim, and Forge delete-and-recreate governance through gitmap repo-rebuild and gitmap_repo_rebuild.
trigger: always_on
---

# Repository History Rebuild & Storage Reclaim Governance

1. **Zero Raw Forge Deletion:** NEVER delete a remote Forge repository (`GitLab`, `GitHub`) using raw `glab api -X DELETE`, `gh api -X DELETE`, or `curl`.
2. **Mandatory Native Toolchain:** Always route multi-GiB history rebuilds, LFS backups, manifest/author sanitization, and atomic delete-and-recreate flows through `gitmap repo-rebuild` (`gitmap rebuild`, `gitmap gitlab rebuild`) or MCP tool `gitmap_repo_rebuild` (guided by prompt `repo_rebuild_runbook`). Simple tag deletions continue using `gitmap tag`.
3. **Dry-Run First & 3 Safety Interlocks:** Always leave `dry_run=true` first (`inspect` -> `run --dry-run`). Before unlocking destructive `delete-recreate`, ensure:
   - `orphan-repo/` passes `git fsck --full` with exact kept tag count and `git repack -ad` (NEVER `git gc --aggressive`).
   - `lfs-manifest.json` exists with `0` missing and `0` corrupt LFS OIDs (`SHA-256` & byte-size verified).
   - Both `--execute` and `--confirm-delete <exact-project-slug>` are explicitly supplied.
4. **Resumable Audit State:** Record checkpoints in `data/reporebuild.db` (`RebuildRun`, `RebuildStepCheckpoint`, `RebuildTagArtifact`, `RebuildLfsObject`, `RebuildVerifyCheck`) and resume interrupted runs with `--resume <run-id>`.
