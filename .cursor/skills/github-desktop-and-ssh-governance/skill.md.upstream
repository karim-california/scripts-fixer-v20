---
name: github-desktop-and-ssh-governance
description: >-
  Autonomously diagnose, repair, and govern GitHub Desktop authentication, SSH identity synchronization, url.insteadOf prefix matching, and repository namespace governance across Linux and Windows fleet nodes.
---

# GitHub Desktop & SSH Governance

> **Invocation:** `@[github-desktop-and-ssh-governance](directory;.agents/skills/github-desktop-and-ssh-governance)`

Autonomously resolves authentication freezes, browser sign-in modals, and permission rejections in GitHub Desktop and Git operations across developer workstations (such as Ubuntu node `u1`).

## 1. When to Use This Skill

Activate this skill when:
- GitHub Desktop displays: `"Sign in using your browser: Git requesting credentials to access https://github.com/ ."`.
- Git commands hang indefinitely on `git-credential-desktop get`.
- Pushes fail with `ERROR: Permission to <owner>/<repo>.git denied to karim-california`.
- Remote repositories have HTTPS URLs or embedded tokens (`https://ghp_...@github.com/...`) instead of SSH.
- `url."git@github.com:".insteadOf` rules in `~/.gitconfig` fail to rewrite HTTPS requests.

## 2. Core Operational Workflow

### Step 1: Terminate Hanging Subprocesses
If GitHub Desktop is blocked by an active push/fetch operation:
```bash
kill $(pgrep -f "git push origin") 2>/dev/null || true
kill $(pgrep -f "git-credential-desktop") 2>/dev/null || true
```

### Step 2: Validate & Fix `~/.gitconfig` URL Rewrites
Verify that `url.insteadOf` does NOT contain leading or trailing whitespace:
```bash
git config --global --unset-all "url. git@github.com:.insteadof" 2>/dev/null || true
git config --global "url.git@github.com:.insteadOf" "https://github.com/"
git config --global --add "url.git@github.com:.insteadOf" "git://github.com/"
git config --global --add "url.git@github.com:.insteadOf" "ssh://git@github.com/"
```
Also mirror to `/root/.gitconfig` when operating in elevated Linux environments.

### Step 3: Enforce `karim-california` Namespace Ownership
1. For any repository belonging to an upstream or third-party namespace (`aukgit`, `garrytan`, `Evatix`):
   ```bash
   gh repo fork <upstream>/<repo> --clone=false
   ```
2. Update the local `origin` remote:
   ```bash
   git -C <repo-path> remote set-url origin git@github.com:karim-california/<repo>.git
   ```

### Step 4: Convert HTTPS Remotes to SSH
Ensure all local repositories in developer directories (`~/git-work/`) use pure SSH:
- No `https://github.com/...` remotes.
- No embedded PAT tokens (`https://ghp_...@github.com/...`).
- Pure SSH format: `git@github.com:karim-california/<repo>.git`.

### Step 5: Synchronize SSH Agent & Keyring
1. **Load SSH Identity:**
   ```bash
   SSH_AUTH_SOCK="/run/user/$(id -u)/openssh_agent" ssh-add ~/.ssh/id_rsa
   ```
2. **Store GitHub Token in GNOME Keyring:**
   ```bash
   echo "<github_token>" | secret-tool store --label="GitHub - https://api.github.com" service "GitHub - https://api.github.com" account "karim-california"
   ```
3. **Mirror SSH Credentials to Root:**
   ```bash
   sudo cp -f ~/.ssh/id_rsa ~/.ssh/id_rsa.pub ~/.ssh/config ~/.ssh/known_hosts /root/.ssh/
   sudo chmod 600 /root/.ssh/id_rsa /root/.ssh/config
   ```

### Step 6: Verify Fleet State
1. Test SSH connection:
   ```bash
   ssh -T git@github.com
   ```
   Expected output: `Hi karim-california! You've successfully authenticated`.
2. Inspect fleet status:
   ```bash
   gitmap status
   gitmap gd sync-ssh [repo-dir]
   gitmap +login status --json
   ```
   Verify all repositories report clean status and per-repo `--pssh` / `core.sshCommand` SSH aliases stay synchronized with GitHub Desktop without credentials prompts.

### Step 7: Respectful Conditional `GH_TOKEN` / Multi-Provider Cleanup
If `gh auth login` device flow or `gh api user` is blocked by an expired `GH_TOKEN` / `GITHUB_TOKEN`:
- Run `gitmap +login repair` (or `gitmap login --status --fix-stale-token`) or use the interactive `gitmap +login` hub (`GitHub`, `GitLab`, `Azure DevOps`, `Bitbucket`, `Gitea`, `Custom`).
- GitMap **probes GitHub first**: valid (`200 OK`) and unreachable tokens stay **untouched**, while explicitly rejected (`401`/`403`) tokens are removed selectively per source with masked hints only (`ghp_****1234`).

### Step 8: Automated `ssh deploy-keys` `url.insteadOf` Hygiene & `RCA-91` GCM Popup Prevention
- **Verified `url."git@github.com:".insteadOf` Automation:** Run `gitmap ssh deploy-keys` (preview first with `--dry-run --json`, or opt out via `--skip-insteadof`). GitMap verifies `ssh -o BatchMode=yes -T git@github.com` before applying byte-exact, zero-whitespace `url."git@github.com:".insteadOf = https://github.com/` (`RCA-01.10`), strips whitespace-corrupted entries, and ensures `IdentitiesOnly yes` on `Host github.com` — without ever writing a global `Host gitlab.com` stanza (`RCA-84`) or overwriting repo-local `core.sshCommand` / PAT-embedded remotes (`RCA-88`).
- **`RCA-91` Non-Interactive GCM Popup Prevention:** GitMap injects `GIT_CONFIG_COUNT=1` (`credential.interactive=never`), `GCM_INTERACTIVE=never`, `GCM_MODAL_PROMPT=false`, `GCM_GUI_PROMPT=false`, `GIT_TERMINAL_PROMPT=0`, and `GCM_NO_PERSIST=1` across `BuildSafeGitEnvWithBase`, `QueryGitCredentialFill`, and all network Git subprocesses (never setting `GCM_CREDENTIAL_STORE=cache` on Windows per `RCA-58`), propagates `--to-ssh` automatically on `gitmap pa --ssh` (opt out with `--https`), and prevents explicit `git@`/`ssh://` URLs from downgrading to HTTPS during clone/reclone.
