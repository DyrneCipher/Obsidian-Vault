---
title: AI agent security — OWASP agentic applications top 10 (2025)
aliases: [agentic security, OWASP agentic, AI agent threats]
created: 2026-06-20
tags: [atomic, dyrne/security, dyrne/ai-landscape, b-canon, cat/clean]
up: "[[domains/security/_MOC_security]]"
related: "[[domains/security/capability-honesty-as-security]], [[domains/ai-landscape/agent-tooling-landscape]], [[domains/ai-landscape/digital-egregores-attention-sustained-thoughtforms]]"
status: live
authority: B-CANON
provenance: "Dyrne night-work 2026-06-19: OWASP Top 10 for Agentic Applications (released Dec 2025); Digital Applied (2025); Tigera.io (2026); OWASP LLM Top 10"
---

# AI Agent Security — OWASP Agentic Applications Top 10 (2025)

## Core threat landscape for autonomous AI agents

OWASP released the first **Top 10 for Agentic Applications** on December 9, 2025, shaped by 600+ security experts. This is the new standard reference for AI agent security.

### The 10 risks (summary)

| ID | Risk | Severity | One-line description |
|----|------|----------|---------------------|
| ASI01 | Agent Goal Hijack | **Critical** | Attacker redirects the agent's objective |
| ASI02 | Tool Misuse & Exploitation | **Critical** | Agent uses legitimate tools for malicious ends |
| ASI03 | Identity & Privilege Abuse | **Critical** | Agent acts beyond its authorised scope |
| ASI04 | Supply Chain Vulnerabilities | High | Compromised models, datasets, or orchestration tools |
| ASI05 | Unexpected Code Execution | **Critical** | Agent executes code it shouldn't |
| ASI06 | Memory & Context Poisoning | High | Persistent corruption of agent memory across sessions |
| ASI07 | Insecure Inter-Agent Communication | High | Compromised agent-to-agent channels |
| ASI08 | Cascading Failures | Medium | One agent failure triggers systemic collapse |
| ASI09 | Human-Agent Trust Exploitation | Medium | Human over-trusts or under-trusts agent output |
| ASI10 | Rogue Agents | High | Agent operates outside intended boundaries |

### Prompt injection (ASI01-adjacent)
- Appears in **73% of production AI deployments** audited
- Vectors: README files, code comments, external data sources, user input
- Impact: data exfiltration, security bypass, malicious code injection, unauthorized commands
- The **"Lethal Trifecta"** (Martin Fowler/ThoughtWorks): when sensitive data + untrusted content + external communication channels coexist, data exfiltration is possible even without traditional "hacking"

### Memory & Context Poisoning (ASI06) — persistent unlike prompt injection
- Agentic systems persist context across sessions → corruption is **permanent until explicitly cleared**
- Attack surface: _agent/workings/, cron output, memory files, any persistent context the agent reads at startup
- **Dyrne implication**: SOUL.md, memory.md, and _agent/ are high-value targets — protect from injection at every input point

### Zero Trust for AI Agents — minimal implementation
- Real-time authentication per action (not per session)
- Least-privilege tool access (agent can only use tools it needs for current task)
- Short-lived capability tokens refreshed per-task
- Behavioral baselines for anomaly detection
- Audit lineage: every decision traceable to source

### Gartner prediction (2026)
By end of 2026: **40% of enterprise applications** will feature embedded AI agents (up from <5% in 2025). Creates immediate governance crisis — most enterprises cannot inventory what agents are running in their environment. **Shadow agent risk** = the new shadow IT.

### Dyrne's exposure
- Hermes agent runs with broad tool access (browser, terminal, file, web)
- Cron jobs run autonomously → if one is compromised, it has full agent capabilities
- Sub-agents spawned via delegate_task inherit parent permissions
- **Mitigation**: per-cron tool restriction (already noted in security/_MOC pending); capability-based authorization per agent
