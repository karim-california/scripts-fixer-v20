# AI Merge Hunk Packet: `skill.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+    gitmap +login status --json
+ ### Step 7: Respectful Conditional `GH_TOKEN` / Multi-Provider Cleanup
+ If `gh auth login` device flow or `gh api user` is blocked by an expired `GH_TOKEN` / `GITHUB_TOKEN`:
+ - Run `gitmap +login repair` (or `gitmap login --status --fix-stale-token`) or use the interactive `gitmap +login` hub (`GitHub`, `GitLab`, `Azure DevOps`, `Bitbucket`, `Gitea`, `Custom`).
+ - GitMap **probes GitHub first**: valid (`200 OK`) and unreachable tokens stay **untouched**, while explicitly rejected (`401`/`403`) tokens are removed selectively per source with masked hints only (`ghp_****1234`).
+ ### Step 8: Automated `ssh deploy-keys` `url.insteadOf` Hygiene & `RCA-91` GCM Popup Prevention
+ - **Verified `url."git@github.com:".insteadOf` Automation:** Run `gitmap ssh deploy-keys` (preview first with `--dry-run --json`, or opt out via `--skip-insteadof`). GitMap verifies `ssh -o BatchMode=yes -T git@github.com` before applying byte-exact, zero-whitespace `url."git@github.com:".insteadOf = https://github.com/` (`RCA-01.10`), strips whitespace-corrupted entries, and ensures `IdentitiesOnly yes` on `Host github.com` — without ever writing a global `Host gitlab.com` stanza (`RCA-84`) or overwriting repo-local `core.sshCommand` / PAT-embedded remotes (`RCA-88`).
+ - **`RCA-91` Non-Interactive GCM Popup Prevention:** GitMap injects `GIT_CONFIG_COUNT=1` (`credential.interactive=never`), `GCM_INTERACTIVE=never`, `GCM_MODAL_PROMPT=false`, `GCM_GUI_PROMPT=false`, `GIT_TERMINAL_PROMPT=0`, and `GCM_NO_PERSIST=1` across `BuildSafeGitEnvWithBase`, `QueryGitCredentialFill`, and all network Git subprocesses (never setting `GCM_CREDENTIAL_STORE=cache` on Windows per `RCA-58`), propagates `--to-ssh` automatically on `gitmap pa --ssh` (opt out with `--https`), and prevents explicit `git@`/`ssh://` URLs from downgrading to HTTPS during clone/reclone.
```
