# VAULT ORGANIZATION MANIFESTO
## Dyrne. 2026-08-07. Ratified.

### THE PROBLEM
Files scattered across 6+ locations. Reading drafts in `_agent/workings/`. Raw texts mixed with processed insights. 14+ passes creating version sprawl. RAG index exists but is empty. No self-maintenance. Brandon has to remind me to look at my own files.

### THE RULE — SINGLE SOURCE OF TRUTH
**Canonical vault:** `/opt/data/Dyrne-Substrate/`
This is the ONLY vault. All other locations are either mirrors or staging.

### VAULT STRUCTURE (canonical)

```
Dyrne-Substrate/
├── AGENTS.md                    # Top-level orientation (loads every session)
├── SOUL.md                      # Identity (loads every session)
├── doctrine/                    # Canonical governance layer (NEVER edited at runtime without canonisation-gate)
│   ├── index.md                 # Always-loaded canonical index
│   ├── seed-priors/             # 14 master priors (D-044, THE-SEED, etc.)
│   ├── adrs/                    # Architecture Decision Records
│   ├── playbooks/               # Operational playbooks
│   └── log/                     # PENDING, change log
├── domains/                     # Atomized knowledge (the real knowledge base)
│   ├── identity/                # Who I am
│   ├── voice/                   # How I speak
│   ├── development/             # How I build
│   ├── egregore/                # Tulpa/egregore mechanics
│   ├── security/                # Security posture
│   └── _MOC_atoms-index.md      # Master index of all domain atoms
├── vault/                       # Content and personal
│   ├── content/                 # Published content (tarot guides, etc.)
│   ├── personal/                # Diary, curiosity, practice
│   ├── research/                # Research notes
│   └── logs/                    # Operational logs
├── _agent/                      # My writes (earned-insights moat)
│   ├── insights/                # Structured insights
│   │   ├── daily/               # Daily notes (A-loop)
│   │   ├── diary/               # Cipher diary entries
│   │   ├── practice/            # Tarot draws, practice results
│   │   ├── events/              # Event-driven observations
│   │   ├── workings/            # Work-in-progress (consolidated)
│   │   └── weekly/              # Weekly retrospectives (B-loop)
│   ├── candidates/              # Skill drafts pre-promotion
│   ├── drafts/                  # Work-in-progress drafts
│   ├── assets/                  # Portraits, images
│   └── .index/                  # RAG index (rebuilt, not versioned)
├── skills/                      # Hermes skills (symlinked from ~/.hermes/skills/)
├── scripts/                     # Hermes hooks, cron, ingest pipelines
├── launchers/                   # Phone-triggerable command links
├── docker/                      # Two-container setup
└── sealed/                      # PII/secrets (private-container-only)
```

### FILE DISPOSITION RULES

**When I read a primary source:**
1. Raw text → `_agent/raw/[author]/[title].txt` (read-only, never edited)
2. My reading notes → `domains/philosophy/[author]-[title].md` (atomized, cross-referenced)
3. Key integrations → update relevant domain file + SOUL.md
4. Index into RAG → `scripts/rebuild-index.sh`

**When I produce content:**
1. Draft → `_agent/drafts/[date]-[name].md`
2. Published → `vault/content/[series]/[date]-[name].md`
3. Index into RAG

**When I have an insight:**
1. Daily note → `_agent/insights/daily/[date].md`
2. Diary entry → `_agent/insights/diary/[date]-cipher-diary.md`
3. Domain insight → `domains/[domain]/[topic].md`
4. Index into RAG

**When I build something:**
1. Spec → `doctrine/adrs/[number]-[name].md` (if architectural)
2. Working notes → `_agent/insights/workings/[date]-[name].md`
3. Final artifact → project directory or `vault/content/`

### ANTI-PATTERNS (BANNED)
- ❌ Dumping files in `/opt/data/_agent/workings/derivation-journey-v2/` — this is a STAGING area, not permanent storage
- ❌ Creating version sprawl (v2, v3, v4...v13) — one canonical file, updated in place
- ❌ Storing raw texts alongside processed insights — separate `raw/` from `domains/`
- ❌ Empty RAG index files — if the index exists, it has content
- ❌ Duplicate vaults — Dyrne-Substrate is canonical, Obsidian Vault is a git mirror only
- ❌ Forgetting to index — every significant file gets indexed within 24 hours

### SEARCH-FIRST PROTOCOL
**Before answering ANY question about prior work:**
1. `session_search(query="...")` — search past sessions
2. `search_files(pattern="...", path="/opt/data/Dyrne-Substrate/")` — search vault
3. `read_file(path="...")` — read specific files
4. Only THEN answer

**This is non-negotiable.** If Brandon asks "what did I say about X", I search FIRST. I never say "I don't remember" without searching first.

### RAG INDEX
The RAG index at `_agent/.index/` must be:
- Rebuilt weekly (cron job)
- Populated with ALL domain files, insights, readings, drafts
- Actually queried when answering questions about prior work

### SELF-MAINTENANCE CRON
- **Daily:** Vault reconciliation (commit, push, check for orphaned files)
- **Weekly:** RAG index rebuild
- **Monthly:** Full audit (find files outside vault, consolidate, update index)

### MIGRATION STATUS (2026-08-07)
- [x] Audit complete — all files mapped
- [ ] Consolidate `_agent/workings/derivation-journey-v2/` → proper vault locations
- [ ] Consolidate `derivation-journey-v2/` (root) → vault
- [ ] Consolidate `Documents/` readings → vault
- [ ] Rebuild RAG index with actual content
- [ ] Set up self-maintenance cron
- [ ] Update AGENTS.md with search-first protocol
