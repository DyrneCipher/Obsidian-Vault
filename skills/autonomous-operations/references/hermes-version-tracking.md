# Hermes Agent Version Tracking

*Reference for the daily-hermes-research cron. Updated each research cycle.*

## Current State (2026-06-04)

| Attribute | Value |
|-----------|-------|
| **Installed** | v0.13.0 (2026.5.7) |
| **Latest** | v0.15.2 (2026.5.29) |
| **Gap** | 2 major versions behind |
| **Update blocked** | Root-owned venv (`/opt/hermes/.venv/` owned by root, running as `hermes`) |
| **Fix** | `sudo chown -R hermes:hermes /opt/hermes/.venv/` then `pip install --upgrade hermes-agent` |
| **Flagged since** | 2026-06-03 (3+ days) |

## What We're Missing (v0.14-v0.15)

| Feature | Version | Impact on Our Operation |
|---------|---------|------------------------|
| Kanban Multi-Agent Platform | v0.15.0 | Could parallelize Velum dev + content production |
| 47% fewer per-turn calls | v0.15.0 | Lower token spend on every session |
| Skill Bundles | v0.15.0 | Faster workflow loading |
| Bitwarden Secrets | v0.15.0 | Cleaner credential management |
| Promptware Defense | v0.15.0 | Security hardening |
| ntfy | v0.15.0 | Self-hostable push notifications |
| MCP Catalog | v0.15.0 | Vetted MCP server discovery |
| Self-evolution (DSPy+GEPA) | External | Skill optimization from real traces (~$2-10/run) |

## Research Log

### 2026-06-04
- Confirmed v0.15.2 latest (May 29, 2026)
- Attempted `pip install --upgrade` — blocked by root-owned venv
- All 7 cron jobs healthy
- Self-evolution repo at 3.8k stars (up from 3.7k)
- Skills.sh catalog: 19,932 entries
- GitHub: 178k stars, 30.5k forks

### 2026-06-03
- First daily research cycle
- Identified v0.13.0 → v0.15.2 gap
- `hermes update` blocked by approval requirement
- Documented all major features in daily report

## Platform Statistics (2026-06-04)
- GitHub stars: 178k (30.5k forks)
- 23 messaging platforms
- 19,932 skills in catalog
- 321+ contributors to v0.15.0
- #1 agent on OpenRouter (224B tokens/day)
