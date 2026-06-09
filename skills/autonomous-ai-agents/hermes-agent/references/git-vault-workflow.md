# Git Workflow — Obsidian Vault

Target repo: `DyrneCipher/Dyrne-Substrate`
Local path: `/opt/data/Documents/Obsidian Vault`
Remote: `git@github.com:DyrneCipher/Dyrne-Substrate.git` (SSH) or HTTPS

## Workflow

```bash
git add -A
git commit -m "Descriptive message — what changed and why"
git push origin main
```

## Conventions

- Commit messages: describe WHAT changed and WHY. "Add post-quantum crypto engagement" not "update files"
- Push after each logical batch. Don't accumulate un-pushed work across multiple sessions
- Force push ONLY when remote object corruption makes clean push impossible (see pitfalls)
- NEVER delete `.git` directory — vault integrity depends on git

## Pitfalls

1. **`git status` reveals unexpected files** — if a file shows up that doesn't belong (e.g., a Python script from a prior session's cryptopals work), investigate before committing
2. **Remote object corruption** — if `git push` fails with object corruption errors, reinitialize the repo (preserve all vault files, reinit, force-push). Happened twice in June 2026 sessions
3. **`cd &&` parsing** — NEVER use `cd /path && command` in terminal. Always use `workdir` parameter
4. **Stale remote-tracking refs** — after reinitializing, run `git remote prune origin` to clean up

## Auth

Repo uses HTTPS token auth (stored in git credential store). Token is configured for `DyrneCipher` org. If push fails with auth error, the token may need refreshing (Brandon's action).
