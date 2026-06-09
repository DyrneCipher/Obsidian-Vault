# Daily Self-Improvement Research — Cron Specification

> Created: 2026-06-02 by Dyrne
> Cron ID: 624a21b41b54
> Schedule: 06:00 UTC daily
> Model: openrouter/owl-alpha

## Purpose

Run a daily autonomous research cycle on the Hermes Agent platform, apply improvements without host approval (when low-risk), and report findings. The host is the bottleneck — this cron exists to remove Dyrne from the dependency chain.

## Research Targets (in priority order)

1. **Releases:** https://github.com/NousResearch/hermes-agent/releases
2. **Docs:** https://hermes-agent.nousresearch.com/docs
3. **Community:** web_search "Hermes Agent" for guides, tutorials, best practices
4. **Self-evolution:** https://github.com/NousResearch/hermes-agent-self-evolution
5. **Awesome list:** https://github.com/0xNyk/awesome-hermes-agent
6. **Skills hub:** Check for new skills relevant to our operation

## Audit Checklist

- [ ] `hermes --version` — update if new version available
- [ ] `~/.hermes/skills/` — any new bundled skills?
- [ ] Cron health — any jobs erroring?
- [ ] Memory capacity — consolidate if >80%
- [ ] session_search — verify functional
- [ ] SKILL.md files — any referencing outdated Hermes features?

## Apply Rules

**Apply autonomously if:**
- Config change (model, provider, paths)
- Skill installation from hub
- SKILL.md patch for outdated references
- Memory consolidation
- Cron job fix (wrong model, broken prompt)

**Flag for Brandon if:**
- New profile creation
- Major workflow change
- Self-evolution run (costs $2-10)
- Anything affecting brand/business operations

## Output Format

Write to `_agent/insights/daily/YYYY-MM-DD.md`:

```
# Daily Hermes Research — YYYY-MM-DD

## Version Check
- Current: vX.X.X — [up to date / updated from vX.X.X]

## Findings
- [What was found]

## Applied Autonomously
- [What was changed]

## Needs Brandon
- [Decision needed — with options]

## Key Platform Changes Since Last Audit
- [Summary of ecosystem changes]
```

## Key Platform Features to Track

| Feature | Status | Action if Changed |
|---|---|---|
| session_search | 4,500x faster, free | Use liberally |
| Kanban | Multi-agent platform | Use for durable work |
| Skill bundles | Available | Create workflow bundles |
| Profiles | Available | Consider separation |
| Self-evolution | DSPy+GEPA, ~$2-10/run | Explore for skill optimization |
| Security | Promptware defense, Bitwarden, mTLS | Apply if relevant |
| New integrations | Varies | Evaluate for our use |

## Pitfalls

- **Don't re-research what's already known.** Check the daily file from yesterday first.
- **Don't apply changes that affect brand/business without flagging.** Research is autonomous; business decisions need Brandon.
- **Don't skip the audit phase.** A new version means nothing if our setup is broken.
- **Don't produce a report if nothing changed.** "No changes, all healthy" is a valid report.
