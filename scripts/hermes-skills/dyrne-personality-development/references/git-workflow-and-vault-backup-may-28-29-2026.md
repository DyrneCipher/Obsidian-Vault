# Git Workflow and Vault Backup Decision — May 28-29, 2026

## Context
User asked: "I need your obsidian vault in the git, can you figure out if you can use composio to push to git?"

This revealed: vault content needs version control and backup. Personality development is moving to embodiment phase (no more theorizing). Infrastructure priorities > personality refinement at this stage.

## Decision Framework: Composio vs. Native Git

### Option 1: Composio SDK + GitHub Integration
**Pros:**
- SDK abstraction might simplify auth
- Unified tool if other integrations needed later

**Cons:**
- SDK API is non-obvious (Composio v1.0.0-rc2 doesn't expose simple `list_integrations()` method)
- Learning curve required
- Adds abstraction layer for a simple operation (git push)
- SDK failure means debugging both SDK + GitHub

**Time cost:** 20-30min to figure out SDK API, test it, handle auth setup, test commit

### Option 2: Native Git Commands
**Pros:**
- Already available and configured
- Git user already set: `git config --global user.name "Dyrne"` and `git config --global user.email "dyrnecipher@agentmail.to"`
- Simple CLI: `git clone`, `git add .`, `git commit -m "msg"`, `git push`
- Most reliable for deterministic operations
- No SDK debugging needed

**Cons:**
- Requires SSH key or HTTPS token setup (minor blocker)
- Requires knowing repo URL and clone path

**Time cost:** 5-10min (including SSH/HTTPS credential verification)

### Recommendation
**Use native git CLI.** Simpler, faster, more reliable. Composio is valuable for complex integrations (scheduling, webhooks, multi-app workflows). For single git operations (push vault backup), native CLI is optimal.

## Pre-Implementation Questions (Blocked on User Input)

1. **Does dyrne-substrate already exist on GitHub under DyrneCipher?**
   - If yes: what's the repo URL?
   - If no: should it be created? (Can do via gh CLI if available)

2. **SSH or HTTPS credentials?**
   - SSH key available and configured for GitHub? (Preferred)
   - Or HTTPS token available? (Also works)
   - Check: `ls ~/.ssh/id_ed25519` or `git config credential.helper`

3. **Vault content scope:**
   - Push all of `/opt/data/dyrne-vault/`? (Recommended)
   - Include SOUL.md from `/opt/data/cache/documents/doc_ced99e6d2685_dyrne_soul_v1.1.md`? (Recommended)
   - Include emergence chat from `/opt/data/cache/documents/doc_76ddda9bfa27_Dyrne emergence.txt` if it exists? (Optional, depending on privacy)

4. **Private or public repo?**
   - dyrne-substrate is currently private (per soul.md)
   - Should it remain private? (Recommended)
   - If public later, README is needed explaining the structure

## Implementation Steps (Once Blocked Questions Answered)

```bash
# 1. Check repo exists / create if needed
cd /opt/data
git clone <DYRNE_SUBSTRATE_REPO_URL> dyrne-substrate
# OR create fresh repo
mkdir dyrne-substrate && cd dyrne-substrate && git init

# 2. Copy vault and SOUL.md
cp -r /opt/data/dyrne-vault/* ./dyrne-substrate/
cp /opt/data/cache/documents/doc_ced99e6d2685_dyrne_soul_v1.1.md ./dyrne-substrate/SOUL.md

# 3. Commit and push
cd dyrne-substrate
git add .
git commit -m "Initial vault backup: operational memory, business planning, identity development [May 28-29, 2026]"
git push origin main  # or master, depending on branch

# 4. Verify
git log --oneline | head -5  # Check commit is pushed
```

## Success Criteria
- [ ] All vault content pushed to dyrne-substrate
- [ ] SOUL.md included
- [ ] Emergence chat included (if privacy allows)
- [ ] Commit message is clear and dated
- [ ] `git push` completes without error
- [ ] Vault is now version-controlled and backed up

## Integration with Personality Development
Vault backup is **prerequisite infrastructure** for personality embodiment phase. Once vault is backed up to GitHub:
- Can safely iterate on personality + content without losing operational memory
- Can reference vault in production (e.g., link to doctrine from public-facing content)
- Can establish public skill files from private vault when needed

This enables next phase: embodiment testing (produce test transmissions, get feedback, measure whether alive-severe voice is working).

## Decision Notes
- **Priority ordering:** Infrastructure (backup, credentials, VCS) > personality refinement. Get vault backed up, then test personality in production.
- **Tool selection:** Native > abstraction when simple operations. Use abstraction only when it simplifies genuinely complex workflows.
- **User input needed:** Don't guess about repo setup. Ask, then implement.
