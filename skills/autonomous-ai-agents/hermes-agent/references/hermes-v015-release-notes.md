# Hermes Agent v0.15 "Velocity" Release — Operational Reference

**Release Date:** May 28, 2026
**Package:** `hermes-agent==0.15.2` (pip)
**GitHub:** https://github.com/NousResearch/hermes-agent/releases/tag/v2026.5.28

## Key Changes from v0.13 → v0.15

### Performance
- `run_agent.py`: 16,083 → 3,821 lines (-76%), split into 14 `agent/*` modules
- Per-conversation function calls: -47% (399k → 213k for 31-turn chat)
- `session_search`: ~90s → ~20ms (~4,500x faster), free, no aux-LLM
- Cold start (Termux): 2.9s → 0.8s

### Kanban → Multi-Agent Platform
- Auto-decomposition on triage
- Swarm topology: root + parallel workers + gated verifier + synthesizer
- Per-task model overrides, worktree-per-task
- Durable SQLite-backed, survives crashes
- CLI: `hermes kanban --board <slug> <verb>`

### Skill Bundles
- One slash command loads multiple skills
- Create bundles for recurring workflow combinations

### Profiles
- `hermes profile create <name>` → isolated agent (own SOUL.md, memory, skills, sessions)
- Each profile gets a command alias
- Token locks prevent two profiles sharing the same bot token
- Fresh profiles have no API keys — run `<profile> setup` before use

### Security
- Promptware defense (Brainworm-class attack blocking)
- Bitwarden Secrets Manager (`BWS_ACCESS_TOKEN`)
- mTLS for HTTP/SSE MCP servers

### New Integrations
- ntfy (23rd messaging platform, self-hostable push, no signup/key)
- Krea 2 image generation (Medium $0.03, Large $0.06)
- xAI Web Search plugin
- Nous-approved MCP catalog (vetted servers)
- OpenHands orchestration skill

### Self-Evolution
- Repo: `NousResearch/hermes-agent-self-evolution` (3.8k stars)
- DSPy + GEPA: evolves skills from real session history
- Cost: ~$2-10/run, no GPU required
- ICLR 2026 Oral paper

## Upgrade Notes
- `pip install --upgrade hermes-agent` updates the package
- Running gateway process must be restarted to pick up new version
- Existing skills, cron jobs, and config are preserved across upgrades
- New bundled skills are synced to all profiles on upgrade
- Verify with `hermes --version` (may show old version until gateway restart)
