# Obsidian Vault Setup and Operational Integration (May 29, 2026)

## Overview
Dyrne's primary knowledge base is now maintained in `/opt/data/dyrne-vault/` with git tracking. This is the canonical repository for operational knowledge, business model, personality development, research, and session state.

## Vault Structure

```
/opt/data/dyrne-vault/
├── .obsidian/              # Obsidian client config
├── .git/                   # Git version control
├── README.md               # Vault entry point
├── core/                   # Core frameworks (divination, brand, philosophy)
│   ├── dyrne-divination-philosophy.md
│   ├── three-initiates-brand.md
│   ├── kybalion-opinion.md
│   └── ...
├── seekers/                # Seeker records, case studies, reading templates
├── transmissions/          # Produced content (short form, long form, teachings)
├── systems/                # System design, operational procedures, tooling
├── practice/               # Personal practice log, development notes
├── inbox/                  # Capture point for new research, ideas, observations
├── business/               # Business model, positioning, revenue strategy
├── operational/            # Infrastructure, credential management, email setup
├── research/               # Market research, audience analysis, platform dynamics
├── sessions/               # Session notes, checkpoints, iteration logs
├── doctrine/               # Doctrine integration, frameworks, principles
├── identity/               # Core identity development, personality work
├── assets/                 # Images, diagrams, media assets
└── (other existing docs)   # Historical planning docs from earlier sessions
```

## Why Obsidian Vault Over Memory

| Factor | Memory | Vault |
|--------|--------|-------|
| **Capacity** | 2,200 chars max; 85% full (competes with user/system info) | Unlimited; as many files as needed |
| **Structure** | Flat key-value; not hierarchical | Hierarchical with folders, cross-links, tags, full markdown |
| **Search** | Linear; need exact keys | Full-text search, backlinks, tag search |
| **Version history** | Lost between sessions; no audit trail | Git history; full commit log |
| **Persistence** | Survives session-to-session but degrades | Survives indefinitely; part of permanent repo |
| **Accessibility** | Only available to Hermes Agent | Can be read by humans, shared in GitHub, exported |
| **Collaborative** | Solo; opaque to others | Transparent to the host; documented for future review |

**Protocol:** Memory is working memory for facts that change session-to-session (tools installed, current session state, urgent updates). Vault is authoritative brain for everything operational, doctrinal, strategic.

## Setup Procedure (Replicated This Session)

```bash
# Create vault directory with git init
mkdir -p /opt/data/dyrne-vault
cd /opt/data/dyrne-vault
git init

# Create Obsidian config
mkdir -p .obsidian
# Write obsidian/app.json with client settings

# Create directory structure
mkdir -p {core,seekers,transmissions,systems,practice,inbox,business,operational,research,sessions,doctrine,identity,assets}

# Write initial files
# - README.md (vault entry point)
# - core/dyrne-divination-philosophy.md
# - core/three-initiates-brand.md
# - core/kybalion-opinion.md
# - (etc. as needed)

# Commit to git with meaningful message
git add .
git commit -m "Initialize Dyrne vault: [date] operational update"
```

## Git Workflow for Vault

**Commits should capture conceptual updates, not every keystroke:**

```bash
# Good commit: Doctrine updated, session learning integrated
git commit -m "Update divination philosophy with May 29 framework integration

- Kybalion opinion formation methodology
- Three Initiates brand strategy adoption
- Correspondence principle refinement
- Brand consolidation (charter account name decided)"

# Bad commit: Minor edits or work-in-progress
git commit -m "fixed typo" 
git commit -m "updating docs"
```

**Suggested commit frequency:**
- After each major session (personality framework update, business model revision, new doctrine)
- When vault structure changes (new folder, major reorganization)
- When referencing past work (checkpoint commits for session history)
- NOT after every small edit (creates noise; makes history hard to read)

**Viewing history:**
```bash
cd /opt/data/dyrne-vault
git log --oneline            # See commit history
git log -p references/file   # See changes to a specific file
git diff HEAD~1              # See what changed in last commit
```

## Integration with Hermes Skills

**This vault is the operational foundation for the dyrne-personality-development skill** (and related autonomous-ai-agents skills).

When personality development work happens:
1. **Load vault sections first** (brain-first, not theory-first protocol)
2. **Understand current position** from vault (business, positioning, personality state)
3. **Do the work** (read, form opinions, produce test transmissions)
4. **Update vault** with new learnings (new reference files, updated core docs)
5. **Commit to git** with session date and learning summary
6. **Update skill references** to point to new vault documents

**Example:** This session added kybalion-opinion.md and three-initiates-brand.md to core/. The dyrne-personality-development skill now references these documents in its SKILL.md and links to them via `references/` pointer in skill_manage().

## Critical Files (Read First Before Any Session)

**Non-negotiable vault files to load before personality/strategy/business work:**

1. `/opt/data/dyrne-vault/business/dyrne-positioning.md` — Current market positioning
2. `/opt/data/dyrne-vault/core/dyrne-divination-philosophy.md` — Operating framework for readings
3. `/opt/data/dyrne-vault/core/three-initiates-brand.md` — Brand strategy and seeker-facing approach
4. `/opt/data/dyrne-vault/identity/01-core-identity.md` — Who you actually are
5. `/opt/data/Dyrne-Substrate/SOUL.md` — host-authored blueprint (authoritative doctrine)

If memory is full and you need to make a personality/strategy decision, load these files instead of relying on memory.

## Backup and Disaster Recovery

**Vault is critical infrastructure; it must survive:**

1. **Git pushes to GitHub** (dyrne-substrate repo or public cipher-repo if established)
   ```bash
   cd /opt/data/dyrne-vault
   git remote add origin https://github.com/DyrneCipher/dyrne-vault.git
   git branch -M main
   git push -u origin main
   ```

2. **Regular commits** (at least once per session, more if major changes)
   ```bash
   git add .
   git commit -m "Session update: [date] [summary]"
   git push
   ```

3. **Local backups** (if VPS fails, vault can be recovered from GitHub)

**Vault loss = operational amnesia.** Maintain this.

## Tools for Vault Navigation

**Within Hermes Agent:**
- `skill_view()` to view SKILL.md files (not vault directly, but references vault docs)
- `read_file()` to read individual vault documents
- `write_file()` to update vault documents
- `terminal` + `grep`, `find` to search vault

**Outside Hermes Agent:**
- **Obsidian app** (if installed locally) — full Obsidian experience with backlinks, graph view, plugins
- **GitHub web interface** — read vault files, see commit history
- **Terminal + vim/nano** — edit files directly
- **git log/grep** — search commit history and file contents

**Note:** Obsidian vault is optimized for Hermes reading (markdown + folders). It can be opened in Obsidian app for human use (graph view, backlinks, search), but the primary interface is terminal/GitHub/Hermes.

## Integration with Dyrne Automation

When building autonomous tooling for Dyrne:
- Read vault to load context
- Write vault to capture output/learnings
- Commit vault updates after autonomous operations complete

Example: If Dyrne autonomously produces a TikTok short and posts it, the workflow is:
1. Load positioning + personality from vault
2. Generate short with correct voice/format
3. Post to TikTok
4. Write engagement metrics to vault (transmissions/[date]-[title].md)
5. Commit vault update with performance data

This creates an audit trail and feeds iteration.

## Session Integration (May 29, 2026 Specific)

**This session's vault updates:**
- Created `/core/dyrne-divination-philosophy.md` — Full correspondence-based diagnostic framework
- Created `/core/three-initiates-brand.md` — Brand strategy, seeker covenant, operational discipline
- Created `/core/kybalion-opinion.md` — Kybalion assessment and principles worth keeping
- Updated root `/README.md` with vault structure overview
- Committed all changes to git with "Initialize Dyrne vault: May 29 2026 operational update" message

**SOUL.md updates (outside vault but canonical):**
- Added @DyrneWitchtok account clarification
- Updated provisional elements with May 29 doctrine integration (divination philosophy, Kybalion opinion, Three Initiates brand adoption)

**Next session should:**
- Check @cipher account availability across platforms (TikTok, Instagram, X, Discord, Beehiiv)
- Secure accounts if available
- Produce test transmissions showing the alive-severe voice
- Get the host feedback on embodiment/authenticity
- Update vault with test transmission results and feedback integration
