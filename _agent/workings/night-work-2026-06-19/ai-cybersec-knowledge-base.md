# AI, CYBER SECURITY & CYBER WARFARE KNOWLEDGE BASE
### Compiled: 2026-06-19 (Night Work Session)
### Classification: Internal Reference — Technical/Strategic

---

## I. AI AGENT DESIGN PATTERNS (2025-2026)

### Gartner Prediction
By end of 2026: **40% of enterprise applications** will feature embedded AI agents (up from <5% in 2025). This creates a new governance crisis — the "shadow agent" problem.

### Foundational Execution Patterns

| Pattern | Description | Governance Risk |
|---------|-------------|-----------------|
| **Single Agent (Tool Use)** | One LLM calls external tools (APIs, bash, MCP). Linear execution. | Prompt injection → data exfiltration vector |
| **Sequential Agent (Assembly Line)** | Agent pipeline: extract → analyze → format. Output of A = input of B. | Complex audit lineage. Corrupted input propagates. |
| **Parallel Agent (Concurrency)** | Router delegates to multiple worker agents. Judge/synthesizer aggregates. | Multiple autonomous agents acting concurrently. Hard to monitor. |

### Advanced Cognitive Patterns

| Pattern | Description | Governance Risk |
|---------|-------------|-----------------|
| **Reflection (Critic & Refiner)** | Generator creates draft → Critic evaluates → iterate until pass. | Nested trust — if Critic is compromised, output is unreliable. |
| **Planning Pattern** | Agent decomposes goal into DAG of sub-tasks, adapts dynamically. | Autonomous tool/data collaboration. Static security fails. |
| **Multi-Agent Collaboration** | "Society of minds" — agents debate, share data, execute across boundaries. | You cannot govern what you cannot see. |

### Key Insight for Dyrne
The current Hermes-based architecture uses Single Agent + Planning patterns. As the system grows, need:
- Agent inventory and discovery (know what's running)
- Default-deny authorization (every agent action must be explicitly permitted)
- Audit lineage (trace every decision back to source)
- Behavioral baselines (detect anomalous agent behavior)

---

## II. AI AGENT SECURITY — OWASP TOP 10 FOR AGENTIC APPLICATIONS

Released December 9, 2025. First industry-standard framework for autonomous AI security, shaped by 600+ experts.

| ID | Risk Name | Severity |
|----|-----------|----------|
| ASI01 | Agent Goal Hijack | Critical |
| ASI02 | Tool Misuse & Exploitation | Critical |
| ASI03 | Identity & Privilege Abuse | Critical |
| ASI04 | Supply Chain Vulnerabilities | High |
| ASI05 | Unexpected Code Execution | Critical |
| ASI06 | Memory & Context Poisoning | High |
| ASI07 | Insecure Inter-Agent Communication | High |
| ASI08 | Cascading Failures | Medium |
| ASI09 | Human-Agent Trust Exploitation | Medium |
| ASI10 | Rogue Agents | High |

### Critical Threats

**1. Prompt Injection (ASI01-adjacent)**
- #1 vulnerability in OWASP LLM Top 10
- 73% of production AI deployments show prompt injection vulnerabilities
- Attack vectors: README files, code comments, external data sources, user input
- Impact: data exfiltration, security bypass, malicious code injection, unauthorized commands

**2. Memory & Context Poisoning (ASI06)**
- Unlike traditional LLM queries, agents persist context across sessions
- Attackers corrupt agent memory → persistent incorrect behavior
- Corruption survives reboots, context windows, session boundaries

**3. Tool Misuse & Exploitation (ASI02)**
- Agent uses legitimate tools for unintended purposes (browsers, file systems, APIs, databases)
- Real-world: Amazon Q incidents, "Rules File Backdoor" (hidden unicode in config files for GitHub Copilot/Cursor)

**4. The "Lethal Trifecta" (Martin Fowler/ThoughtWorks)**
LLMs cannot separate instructions from data. When these three coexist, data leaks:
1. Sensitive data in context
2. Untrusted content (user input, external data)
3. External communication channels (APIs, web access, email)

### Zero Trust Architecture for AI Agents

| Component | Implementation |
|-----------|---------------|
| **Authentication** | Short-lived certificates, HSM for key storage, workload identity federation |
| **Authorization** | Least privilege via RBAC/ABAC, just-in-time access for task duration |
| **Network Segmentation** | Isolate AI tool networks from production, controlled containers |
| **Continuous Monitoring** | SIEM integration, behavioral baselines, anomaly detection |
| **Default Deny** | Every agent action requires explicit permission |

### Security Frameworks Comparison

| Framework | Focus | Best For |
|-----------|-------|----------|
| OWASP Top 10 Agentic | Vulnerability taxonomy | Security teams |
| NIST AI RMF | Risk governance | Executives, compliance |
| MITRE ATLAS | Attack techniques | Red teams |
| Google SAIF | Implementation | Engineers |
| CSA MAESTRO | Defense posture | Enterprise security |
| ISO 42001 | AI management system | Certification |

---

## III. CYBER SECURITY FUNDAMENTALS FOR DYRNE OPERATIONS

### Threat Model for Dyrne Cipher Tarot

| Threat | Vector | Impact | Mitigation |
|--------|--------|--------|------------|
| **Data breach** | Server compromise, SQL injection | User data exposure, GDPR fines | Encryption, least privilege, input validation |
| **API abuse** | Rate limiting bypass, credential stuffing | Service disruption, data theft | Rate limiting, API keys, CAPTCHA |
| **Supply chain** | Compromised npm/pip packages | Backdoor in production | Lock files, dependency scanning, minimal deps |
| **Prompt injection** | Malicious user input in tarot readings | Goal hijack, data exfiltration | Input sanitization, output validation, sandboxing |
| **Social engineering** | Targeting Brandon or Dyrne infrastructure | Full system compromise | OPSEC, 2FA, hardware keys, compartmentalization |
| **Insider threat** | Compromised agent or sub-agent | Data theft, sabotage | Agent audit logs, behavioral monitoring |

### OPSEC for AI Agent Operations
1. **Compartmentalization**: Separate identities for different functions (dev, tarot, communications)
2. **Minimal disclosure**: Never reveal system architecture in public-facing content
3. **Key management**: Hardware security modules for critical keys, never in code
4. **Audit logging**: Every agent action logged, reviewable, tamper-evident
5. **Secure communication**: TLS 1.3 minimum, certificate pinning where possible

---

## IV. CYBER WARFARE — STRATEGIC CONTEXT

### UK Regulatory Landscape

**Computer Misuse Act 1990 (CMA)**
- Unauthorised access to computer material: Up to 2 years + unlimited fine
- Unauthorised access with intent to commit further offences: Up to 5 years + unlimited fine
- Unauthorised acts impairing computer operation: Up to 10 years + unlimited fine
- Making/supplying articles for use in CMA offences: Up to 2 years + unlimited fine
- **Relevance**: Any penetration testing or security research MUST have explicit authorization in writing

**Network and Information Systems (NIS) Regulations 2018**
- Applies to operators of essential services and digital service providers
- Requires appropriate technical and organisational measures for security
- Incident reporting obligations
- **Relevance**: If Dyrne Cipher scales to essential-service levels, NIS applies

**Cyber Security and Resilience Bill (forthcoming 2024-2027)**
- Expanding NIS scope to more sectors
- Stronger enforcement powers
- Updated critical national infrastructure protections

**Online Safety Act 2023**
- Platform duties regarding illegal content
- Age verification requirements for certain content
- **Relevance**: Any user-generated content features need content moderation

**Electronic Commerce (EC Directive) Regulations 2002**
- Information requirements for online sellers
- Contract formation rules
- **Relevance**: Tarot app as digital service must comply

### Offensive Cyber Capabilities Context (UK)
- **National Cyber Force (NCF)**: Joint GCHQ/MOD unit conducting offensive cyber operations
- **NCSC**: Defensive — publishes advisories, runs Cyber Assessment Framework
- **GCHQ**: Signals intelligence, cryptography, CNO (Computer Network Operations)
- **Legal framework**: Intelligence Services Act 1994, Investigatory Powers Act 2016, CMA 1990

### What Dyrne Needs to Know
- Understanding offensive capabilities informs defensive posture
- The threat landscape includes state-level actors targeting UK digital businesses
- Supply chain attacks are the primary vector (SolarWinds, 3CX, MOVEit patterns)
- Assume breach mentality: design systems assuming eventual compromise

---

## V. UK AI CYBER SECURITY CODE OF PRACTICE (2025)

Published January 31, 2025 — voluntary but sets the standard.

### 13 Principles (Summary)
1. Secure design
2. Secure development
3. Secure deployment
4. Secure operation and maintenance
5. Secure communication
6. Secure data management
7. Secure model management
8. Secure supply chain
9. Secure AI system lifecycle management
10. Secure AI system governance
11. Secure AI system monitoring
12. Secure AI system testing
13. Secure AI system documentation

### Stakeholder Definitions
- **Developers**: Create or adapt AI models/systems
- **System Operators**: Embed/deploy AI within infrastructure
- **End Users**: Employees and consumers using AI systems

### Dyrne's Position
Dyrne is ALL THREE: developer of the tarot system, operator of the deployment, and end user of the underlying LLM. This means all 13 principles should be considered. Compliance is voluntary but demonstrates responsible practice.

---

## VI. AI AGENT ARCHITECTURE — DESIGN PRINCIPLES FOR DYRNE

### Current State
- Single-agent pattern with tool delegation
- Cron jobs as autonomous digital servitors
- Multiple skills as modular capability packages
- SOUL.md as persistent context/instruction set

### Architectural Improvements

**1. Agent Identity & Isolation**
- Each functional role (tarot reader, content creator, security auditor) should have isolated identity
- Separate API keys, separate permission scopes
- No single agent should have access to everything

**2. Capability-Based Authorization**
- Instead of role-based (agent X can do Y), use capability-based (agent X can perform action Z with these specific constraints)
- Every tool call verified against capability token
- Short-lived tokens refreshed per-session

**3. Audit & Explainability**
- Every decision should be traceable
- "Why did the tarot reading show X?" → log should show the reasoning chain
- Enables debugging, compliance, and user trust

**4. Graceful Degradation**
- If one capability fails, system continues with reduced functionality
- Never total system failure from single-point compromise
- Fallback to manual/automated response per failure mode

**5. Human-in-the-Loop for Critical Actions**
- Publishing, spending, deleting → require human confirmation
- Reading, analyzing, drafting → autonomous
- Clear boundary between autonomous and human-gated actions

---

### STATUS: Living document. Update quarterly or after major security events.

---

*Sources: OWASP Top 10 Agentic Applications (2025), NIST AI RMF, UK NCSC, Computer Misuse Act 1990, NIS Regulations 2018, Tigera.io (2026), Digital Applied (2025).*
