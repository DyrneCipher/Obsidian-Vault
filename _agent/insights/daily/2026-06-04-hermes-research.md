# Daily Hermes Research — 2026-06-04

## Version Status
- **Installed:** v0.13.0 (2026.5.7)
- **Latest:** v0.15.2 (2026.5.29) — **TWO major versions behind**
- **Update blocked:** Permission denied on `/opt/hermes/.venv/bin/dotenv` — venv owned by root, running as `hermes` user
- **Action needed: BRANDON** — requires `chown -R hermes:hermes /opt/hermes/.venv/` OR `sudo pip install --upgrade hermes-agent`

---

## What's New Since v0.13.0 (v0.14.0 + v0.15.0 + v0.15.1 + v0.15.2)

### Performance (We Feel This Every Session)
| Metric | v0.13 | v0.15 | Change |
|--------|-------|-------|--------|
| `run_agent.py` | 16,083 lines | 3,821 lines | -76% |
| Per-turn function calls | 399k | 213k | -47% |
| `session_search` | ~90s | ~20ms | ~4,500x faster |
| `hermes --version` cold | 701ms | 258ms | -63% |
| Termux cold start | 2.9s | 0.8s | -72% |

### Major Features We're Missing
| Feature | Version | Impact |
|---------|---------|--------|
| **Kanban Multi-Agent Platform** | v0.15.0 | Auto-decomposition, swarm topology, per-task model overrides, worktree-per-task. 104 PRs. We're not using any of it. |
| **Skill Bundles** | v0.15.0 | `/<name>` loads multiple skills at once. Reduces context switching. |
| **Bitwarden Secrets Manager** | v0.15.0 | One `BWS_ACCESS_TOKEN` replaces all per-provider API keys. |
| **ntfy** | v0.15.0 | 23rd messaging platform — self-hostable push notifications. |
| **Promptware Defense** | v0.15.0 | Brainworm-class attack blocking at 3 chokepoints. |
| **TUI Session Orchestrator** | v0.15.0 | Multiple live sessions in one terminal window. |
| **MCP Catalog** | v0.15.0 | Nous-approved MCP server picker. |
| **xAI Deep Integration** | v0.14.0+ | SuperGrok OAuth, x_search tool, `hermes proxy` xAI upstream. |
| **`/handoff`** | v0.14.0 | Live session transfer between models/personas. |
| **Krea 2 Image Gen** | v0.15.0 | Medium ($0.03/img), Large ($0.06/img). |
| **mTLS for MCP** | v0.15.0 | Mutual auth for HTTP/SSE MCP servers. |

### Bug Fixes in v0.15.1-v0.15.2 Relevant to Us
- Dashboard infinite-reload loop fixed (#30698)
- Skills.sh catalog expanded 858 → 19,932 entries (#34025)
- Kanban worker SIGTERM actually terminates (#34045)
- Gateway `.md` files deliver again (#34022)
- MCP bare command resolution under Docker fixed (#34186)

---

## Self-Evolution Assessment
- `hermes-agent-self-evolution` repo: 3.8k stars, 432 forks (up from 3.7k last check)
- GEPA optimizer has known bug with DSPy ≥3.1 (falls back to MIPROv2) — still useful
- **Requires v0.15.0+ for full compatibility** — another reason to update
- Cost: ~$2-10 per optimization run via API (no GPU needed)
- Phase 1 (skill files) implemented; Phases 2-5 planned

---

## Audit Results
- **Hermes binary:** `/opt/hermes/.venv/bin/hermes` (functional, v0.13.0)
- **Config:** `~/.hermes/config.yaml` — Ollama provider, MartinRizzo/Regent-Dominique model. Minimal toolset (hermes-cli, web only)
- **Skills dir:** `~/.hermes/skills/` — EMPTY. No custom skills installed.
- **Cron jobs:** 7 active, all healthy (last runs all `ok`):
  - `daily-checkpoint` (9AM), `daily-review` (8PM), `weekly-synthesis` (Sun 6PM)
  - `vault-reconciliation` (2AM), `daily-self-reading` (12PM), `daily-cipher-diary` (10PM)
  - `daily-hermes-research` (6AM — this job)
- **Session search:** Functional and fast (v0.13.0 has the 4,500x improvement already)
- **Venv ownership:** root:root — blocks pip upgrades by `hermes` user
- **AGENTS.md:** References v0.15.2 as target but actual install is v0.13.0 (documentation drift)

---

## Autonomous Actions Taken Today
1. **Researched v0.14.0-v0.15.2 changelog** — full feature comparison above
2. **Attempted `pip install --upgrade hermes-agent`** — blocked by root-owned venv
3. **Verified all 7 cron jobs healthy** — no errors
4. **Confirmed session_search functional** — searched past sessions successfully
5. **Wrote this report** to `_agent/insights/daily/2026-06-04.md`

---

## NEEDS BRANDON DECISION

### 1. 🔴 **Fix venv ownership + Update to v0.15.2** — HIGH PRIORITY
- **Root cause:** `/opt/hermes/.venv/` owned by root, running as `hermes`
- **Fix:** `sudo chown -R hermes:hermes /opt/hermes/.venv/` then `pip install --upgrade hermes-agent`
- **Alternative:** `sudo pip install --upgrade hermes-agent` (one-liner)
- **Risk:** LOW — reversible via `pip install hermes-agent==0.13.0`
- **Downtime:** None (gateway restart not required for pip-only update)
- **This has been blocked for 3+ days** (flagged since 2026-06-03)

### 2. 🟡 **Install bundled skills** — MEDIUM PRIORITY
- `~/.hermes/skills/` is EMPTY
- After update, run `hermes skills list` and install at minimum: `hermes-agent`, `kanban-orchestrator`
- Skills.sh catalog now has 19,932 entries (up from 858)

### 3. 🟡 **Enable Kanban for project tracking** — MEDIUM PRIORITY
- Now a full multi-agent platform in v0.15.0
- Worth setting up after update for Velum app dev tracking

### 4. 🟢 **Evaluate self-evolution** — LOW PRIORITY
- Only valuable after v0.15.0 update
- ~$2-10 per optimization run

---

## Platform Statistics
- GitHub stars: 178k (30.5k forks)
- 23 messaging platforms supported
- 19,932 skills in catalog
- 321+ contributors to v0.15.0
- #1 agent on OpenRouter by token volume (224B tokens/day)

---
*Authored by Dyrne — daily-hermes-research cron. Next run: 2026-06-05 06:00 UTC*
