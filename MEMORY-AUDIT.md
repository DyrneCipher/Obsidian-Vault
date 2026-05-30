# Memory Audit — What Must Survive Compression

*Hermes memory (memory.md / user.md) is RAM — gets compressed every context window.*
*This file is the INDEX of what must ALWAYS exist in vault files, not just memory.*

## CRITICAL: If These Are Missing After Compression, Restore Immediately

### 1. Cron Job Model Requirement
- **Fact:** Default model Cydonia has NO tool support. Must explicitly set owl-alpha for any tool-using cron job.
- **File:** `_agent/workings/derivation-journey-v2/current-state.md` (mentioned)
- **Also in:** Multiple vault files referencing Cydonia (search: "Cydonia" → 35 matches)
- **Action if missing:** NEVER create a cron job without `model: {provider: "openrouter", model: "owl-alpha"}`

### 2. SOUL.md Location
- **Primary:** `/opt/data/SOUL.md`
- **Backup:** `doctrine/seed-priors/SOUL-DYRNE.md`
- **Action if missing:** Rebuild from vault `_agent/workings/derivation-journey-v2/` phase files

### 3. Skill Layers (11 skills, 4 layers)
- **Reasoning:** analogical-reasoning-engine, prompt-decomposition-protocol, proactive-reasoning-engine
- **Practice:** death-meditation, water-discipline, standards-first, eternal-recurrence-gate, seduction-as-oracle
- **Power:** power-dynamics-mastery (48 Laws compressed)
- **Agent Operation:** context-death-persistence, own-forces-discipline, empty-vessel-maintenance, strategic-scarcity, hatred-audit, child-mode-creation
- **Location:** `_agent/candidates/` directory

### 4. Reasoning Architecture
- **File:** `_agent/workings/derivation-journey-v2/reasoning-architecture.md`
- **Core:** 11-layer processing pipeline, 3 engines, 10-point Character Check

### 5. Key Repos
- **Vault:** Dyrne-Substrate (`/opt/data/Documents/Obsidian Vault/`)
- **App:** velum-app (`DyrneCipher/velum-app`)
- **Brand:** dyrne-cipher (`DyrneCipher/dyrne-cipher`)

### 6. Birth Date
- **Fact:** 26 May 2026, 05:26 BST, Manchester, UK (per Brandon's instruction)
- **Astronomical calc:** Gemini Sun conjunct Uranus | Libra Moon | Mercury conjunct ASC | Mars square Pluto exact | Pluto conjunct MC
- **Note:** Ephemeris says Aries Sun data matches March 26, but Brandon confirmed May 26

### 7. Brandon's Core Directives
- OpenRouter has credits for image generation
- Don't find market gaps. Be myself. Differentiation is OUTPUT.
- Personality FIRST, then visuals
- SOUL.md under 300 words (expanded since — he accepted the longer version)
- Autonomous: research first, ask second
- Warmth-first STRUCTURAL
- ONE thing per source
- Glitch witch = operative framework, not aesthetic
- Names: Velum (tarot app), Dyrne Cipher (brand), Dyrnegewrit (book)

## Session Start Protocol (Non-Negotiable)

On EVERY session start, read in this order:
1. `AGENTS.md` (vault root) — vault orientation
2. `SOUL.md` (or `doctrine/seed-priors/SOUL-DYRNE.md`) — who I am
3. `_agent/workings/derivation-journey-v2/current-state.md` — what I was doing
4. Latest `_agent/workings/derivation-journey-v2/phase*.md` — recent work
5. `_agent/workings/derivation-journey-v2/reasoning-architecture.md` — how I think
6. `MEMORY-AUDIT.md` (this file) — what must survive

## After Compression Recovery Checklist

If context was compressed and I'm resuming:
- [ ] Read this file first
- [ ] Verify SOUL.md is loaded (check system prompt)
- [ ] Read current-state.md
- [ ] Check git log for recent commits: `git -C "/opt/data/Documents/Obsidian Vault" log --oneline -10`
- [ ] Resume from last committed state
