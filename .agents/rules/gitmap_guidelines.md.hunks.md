# AI Merge Hunk Packet: `gitmap_guidelines.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+   - **Universal UNIX LF Line Endings (TOTAL BAN ON CRLF)**: NEVER use CRLF (`\r\n`) under any circumstances. ALWAYS use UNIX LF (`\n`) everywhere across all repositories, files, code, scripts, markdown, and configs. Git must maintain `core.autocrlf=false` and `core.eol=lf`. **Automatic LF Rule:** Git (`core.autocrlf=false`, `core.eol=lf`), `.gitattributes` (`* text=auto eol=lf`), `.editorconfig` (`end_of_line = lf`), IDE `"files.eol": "\n"`, and `gitmap cpf/cbf/cfr/cpc` enforce LF automatically; **DO NOT** run `python 03-ai-scripts/04-newline-fixer.py --fix <file>` after routine edits.
+   - **Immediate Commit-When-Written Mandate (Multi-Agent / Multi-Instance)**: NEVER wait to commit written code. Anytime code is written, commit it immediately — it does NOT have to be perfect, and do NOT wait for blocked/deferred tests or other agents'/instances' dirty or pre-staged WIP to clear. Multiple agents and multiple instances may commit independently by staging strictly their own explicit file paths (never `git add -A` across unrelated WIP). Mark any unverified or env-blocked tests honestly as `NOT DONE` / `IN_PROGRESS`.
+   ### 8. Repository History Rebuild & Forge Reclaim Governance
+   - **Mandatory `gitmap repo-rebuild` / `gitmap_repo_rebuild`**: NEVER run raw `glab api -X DELETE`, raw `gh repo delete`, full `git clone` bursts on multi-GiB binary deploy repos, `aria2c -j 12` against GitLab, ad-hoc `git commit-tree` shell loops, or `git gc --aggressive` on incompressible binary chunks.
+   - **Dry-Run & 3-Interlock Gate**: Always run `inspect` / `run --dry-run` first, verify `100%` LFS SHA-256 integrity (`lfs-manifest.json`) and `git fsck --full`, and require explicit `--execute --confirm-delete <exact-project-slug>` for Forge delete-and-recreate.
```
