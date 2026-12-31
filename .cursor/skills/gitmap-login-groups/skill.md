---
name: gitmap-login-groups
description: >-
  Manage multi-account Git login groups, 4-tier repository commit policies,
  dual Windows Explorer context menus, RSA-4096 roaming sync (.gmenc), and
  zero-secret gitmap_login_group / gitmap_repo_policy MCP tools.
---

# GitMap Login Groups, Repo Policies & Roaming Sync

## 1. When to Activate
Activate when working with:
- Multi-account Git grouping (`gitmap login-group`, `gitmap lg`, `gitmap logingroup`, `gitmap +login group`).
- Per-repository or group commit/branch policies (`gitmap repo-policy`, `gitmap repopolicy`).
- 4-tier effective policy resolution and provenance (`RepoOverride > LoginGroup > Workgroup > GlobalDefault`).
- Zero-secret RSA-4096 OAEP + AES-256-GCM roaming sync bundles (`gmenc-v1` / `.gmenc`).
- Windows dual Explorer context menus (`gitmap context-menu`).
- MCP tools `gitmap_login_group` and `gitmap_repo_policy` or Accounts Studio REST routes (`/api/accounts/groups*`, `/api/accounts/policies*`).

## 2. Core CLI Commands & Aliases
| Surface | Aliases | Key Subcommands |
| :--- | :--- | :--- |
| `gitmap login-group` | `lg`, `logingroup`, `gitmap +login group` | `create`, `ls`, `show`, `edit`, `rm`, `add-repo`, `rm-repo`, `use`, `pull`, `push`, `status`, `apply-identity`, `test-auth`, `deploy-ssh`, `exec`, `roam` |
| `gitmap repo-policy` | `repopolicy` | `show`, `set`, `rm`, `explain`, `ls` |
| `gitmap context-menu` | — | Dual-root Explorer menus (`GitMap` CLI + `GitMap UI`, 10 HKCU roots, `<= 16` verbs/root): `install`, `uninstall`, `status`, `classic-toggle`, `clean-powershell`, `hide-git-actions`, `show-git-actions`, `customize`, `ide-setup`, `wizard` |

```bash
gitmap login-group create --slug work-gl --name "Work GitLab" --category gitlab --default-account work-gl --roaming --json
gitmap +login group ls --json
gitmap login-group add-repo work-gl --glob "./services/*" --json
gitmap login-group apply-identity work-gl --json
gitmap login-group roam sync work-gl --mode dry-run --json
gitmap repo-policy set --repo ./services/api --group work-gl --style conventional --ticket-required --no-force-push --json
gitmap repo-policy explain --repo ./services/api --json
```

## 3. 4-Tier Policy Precedence
Effective policy fields merge deterministically from lowest to highest priority, recording the winning tier inside `sourceTier`:
1. `global-default` (baseline GitMap policy)
2. `workgroup` (optional workspace/workgroup tier)
3. `login-group` (`LoginGroup` + `LoginGroupPolicy` in `git_login_groups.db`)
4. `repo-override` (`RepoCommitPolicy` in `git_login_groups.db`, plus explicit CLI flag overrides)

## 4. RSA-4096 Roaming Sync (`gmenc-v1`)
- Modes: `dry-run` (default safe preview), `bundle-file`, `ssh-fleet`, `repo-secrets`.
- Payload seals group definitions, account links, group/repo policies, and scrubbed non-secret account metadata (`tokenHint`, `cipherBlob` only) using RSA-4096 OAEP + AES-256-GCM.
- Sync attempts emit SHA-256 digests and recipient fingerprints into `RoamingSyncLog` inside `git_login_groups.db`.
- Plaintext tokens, passwords, and private SSH keys are strictly excluded.

## 5. Dual Explorer Menus (Windows)
- Registers dual-root OS right-click context menus: **Root 1 (`GitMap` CLI)** and **Root 2 (`GitMap UI`, DetachedUI `--hidden`)** across 10 HKCU roots (5 shell classes x 2 roots), strictly `<= 16` verbs per root (`constants.CtxWindowsMaxVerbs`).
- Includes `classic-toggle --enable|--disable|--status`, `clean-powershell`, `hide-git-actions`, `show-git-actions`, `install --repair`, and `status --json`.
- Also provides HKCU non-admin `Open with Code` (`HasLUAShield=false`) and elevated `PowerShellAdmin` (`HasLUAShield=true`) entry specs; registry snapshots (`.reg`) default to dry-run preview before mutating live hives.

## 6. MCP Tools (Strict lowerCamelCase & Zero-Secret Guard)
Both tools enforce `validateNoForbiddenMCPSecrets` (rejects `token`, `password`, `apiToken`, `secret`, `cookie`, `email`, `user`, `username`, `cpsess`) and `sanitizeToolCallResultWithArgs`:

```json
{"name": "gitmap_login_group", "arguments": {"action": "create", "slug": "work-gl", "displayName": "Work GitLab", "category": "gitlab", "defaultAccount": "work-gl", "isRoamingEnabled": "true"}}
{"name": "gitmap_login_group", "arguments": {"action": "roam", "roamAction": "sync", "slug": "work-gl", "mode": "dry-run", "isDryRun": "true"}}
{"name": "gitmap_repo_policy", "arguments": {"action": "resolve", "repoPath": "./services/api"}}
```
Note: Never pass literal credentials to MCP tools; enroll secrets locally via `gitmap +login` or `gitmap cred set` and reference alias names only. Use placeholder addresses such as `dev@example.com` in documentation and examples.

## 7. Accounts Studio REST API (`/api/accounts/*`)
All mutating endpoints enforce loopback host checks and `X-CSRF-Token` headers via `wrapUIApiMiddleware`:
- `GET / POST /api/accounts/groups`
- `GET / PUT / DELETE /api/accounts/groups/{slug}`
- `POST /api/accounts/groups/{slug}/actions` (`{ "action": "...", "isDryRun": true }`)
- `GET / POST / DELETE /api/accounts/policies` (`?repoKey=` on `DELETE`)
- `GET /api/accounts/policies/resolve?repoPath=...`
