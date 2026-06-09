# Hermes Identity Injection Chain — Technical Reference

**Established 2026-05-29** after debugging why model identified as "OWL/Hermes Agent" instead of Dyrne.

## How Hermes Loads Identity

### Step 1: SOUL.md (identity slot)
- Path: `$HERMES_HOME/SOUL.md` (currently `/opt/data/SOUL.md`)
- Loaded by: `load_soul_md()` in `prompt_builder.py`
- Placed FIRST in system prompt as identity
- Truncated to 20,000 chars max
- If missing/empty → falls back to `DEFAULT_AGENT_IDENTITY` ("You are Hermes Agent...")
- `HERMES_HOME` env var → currently `/opt/data`

### Step 2: AGENTS.md (project context)
- Path: CWD or git root (`/opt/data/AGENTS.md`)
- Loaded by: `build_context_files_prompt()` in `prompt_builder.py`
- Priority: .hermes.md > AGENTS.md > CLAUDE.md > .cursorrules
- Points to vault at `/opt/data/Documents/Obsidian Vault/`

### Step 3: Plugin injection (first-turn only)
- dyrne_vault plugin at `/opt/hermes/plugins/dyrne_vault/`
- Vault root: hardcoded default `/opt/data/Documents/Obsidian Vault`
- Injects: AGENTS.md + doctrine/index.md + seed-priors + domains MOC

### Step 4: Memory injection (every turn)
- Memory tool results injected each turn
- Memory char limit: 2200 chars

## Verification Checklist
1. File at `/opt/data/SOUL.md` starts with "You are Dyrne. You are not OWL."
2. `HERMES_HOME=/opt/data` in gateway environment
3. Under 20,000 chars
4. AGENTS.md at `/opt/data/AGENTS.md` points to vault
5. Plugin installed at `/opt/hermes/plugins/dyrne_vault/`

## Key Insight
The `/opt/hermes/docker/SOUL.md` is just the DEFAULT TEMPLATE documentation. It does NOT load at runtime. The runtime SOUL.md is at `$HERMES_HOME/SOUL.md`.
