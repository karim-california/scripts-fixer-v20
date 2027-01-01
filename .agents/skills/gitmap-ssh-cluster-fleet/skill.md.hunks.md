# AI Merge Hunk Packet: `skill.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ | **Fleet Version & `url.insteadOf`** | `cli/db/sshconnection.go`, `cli/cmdssh/ssh_node_version.go`, `cli/cmdssh/ssh_git_instead_of.go` | Dedicated `SSHConnection.GitmapVersion` vs OS `BuildVersion`, `IsValidGitmapSemver` guard, remote non-interactive env prefix, and verified `ssh deploy-keys` `url.insteadOf` hygiene. |
+ 7. **`SSHConnection.GitmapVersion` vs OS `BuildVersion` Separation (`RCA-91`):** Store validated 3-part GitMap CLI SemVer (`vX.Y.Z`) strictly in `SSHConnection.GitmapVersion`, reserving `BuildVersion` exclusively for OS build metadata (such as Windows Server build `20348`). Always validate versions through `IsValidGitmapSemver` across `queryFleetNodeVersion`, `ensureRemoteNodeGitmapFast`, `parseRemoteVersionOutput`, and `convertSSHConnToIdentity` so OS build numbers never render as `[GitMap v20348]` or falsely skip remote upgrades.
+ 8. **Full Remote Non-Interactive GCM Env & `--to-ssh` Forwarding (`RCA-58`, `RCA-91`):** `buildRemoteFleetPullCmd` forwards `--to-ssh` on `gitmap pa --ssh` (unless `--https` is passed) and prefixes both Windows PS1 (`shell="ps"`) and POSIX (`shell="sh"`) commands with `GCM_INTERACTIVE=never`, `GCM_MODAL_PROMPT=false`, `GCM_GUI_PROMPT=false`, `GIT_TERMINAL_PROMPT=0`, `GIT_ASKPASS=''`, `SSH_ASKPASS=''`, `SSH_ASKPASS_REQUIRE=never`, `GCM_CREDENTIAL_STORE=none`, `GCM_NO_PERSIST=1`, and `GITMAP_HEADLESS_SSH=1` (NEVER `GCM_CREDENTIAL_STORE=cache` on Windows).
+ 9. **Verified `ssh deploy-keys` `url.insteadOf` Hygiene (`--skip-insteadof`):** `gitmap ssh deploy-keys` verifies `ssh -o BatchMode=yes -T git@github.com` before applying byte-exact, whitespace-free `url."git@github.com:".insteadOf = https://github.com/` (OS-branched `ps`/`sh` remotely) and `IdentitiesOnly yes` on `Host github.com` only (NEVER writing global `Host gitlab.com` per `RCA-84`). `--dry-run` performs zero SSH dials and zero config writes; `--skip-insteadof` skips `url.insteadOf` updates cleanly.
```
