# HermesHub GitHub — Skill Installation Reference

**Source:** https://github.com/amanning3390/hermeshub
**Last synced:** 2026-05-31
**Skills in repo:** 22

## Install Pattern

```bash
cd /tmp && git clone https://github.com/amanning3390/hermeshub.git hermeshub-repo
# Install specific skill:
cp -r hermeshub-repo/skills/<skill-name> /opt/data/skills/
# Or install all new ones:
for skill in hermeshub-repo/skills/*/; do
  name=$(basename "$skill")
  [ ! -d "/opt/data/skills/$name" ] && cp -r "$skill" /opt/data/skills/ && echo "INSTALLED: $name"
done
rm -rf hermeshub-repo
```

## Skills in Repo (22 total)

| Skill | Category | Installed? |
|---|---|---|
| agent-hardening | Security | ✅ |
| api-builder | Development | ✅ |
| arxiv-watcher | Research | ✅ |
| data-analyst | Data | ✅ |
| diagram-maker | Design | ✅ |
| docker-manager | DevOps | ✅ |
| github-workflow | Development | ✅ |
| google-workspace | Productivity | ✅ |
| hermes-workspace | Productivity | ✅ |
| hermeshub-reviewer | Meta | ✅ |
| notion-integration | Productivity | ✅ |
| paperclip | Media | ✅ |
| project-planner | Productivity | ✅ |
| react-reasoning | Development | ✅ |
| relay-for-telegram | Communication | ✅ |
| scrapling | Research | ✅ |
| security-auditor | Security | ✅ |
| skill-factory | Meta | ✅ |
| slack-bot | Communication | ✅ |
| synapse-swarm | Agents | ✅ |
| test-runner | Development | ✅ |
| web-researcher | Research | ✅ |

## Key Skills for Business Operations

- **api-builder** — Scaffold REST/GraphQL APIs with OpenAPI docs. Use for building quiz backends, payment webhooks.
- **data-analyst** — SQL, spreadsheets, statistics. Use for tracking business metrics, revenue analysis.
- **docker-manager** — Docker lifecycle. Use for deploying backends on the VPS.
- **project-planner** — Task decomposition, Gantt charts. Use for launch planning.
- **synapse-swarm** — Multi-agent parallel work. Use for research tasks, content production.
- **web-researcher** — Multi-source research (DDG, Tavily). Use for competitive analysis.
- **skill-factory** — Auto-generate skills from workflows. Use when a new pattern emerges.
