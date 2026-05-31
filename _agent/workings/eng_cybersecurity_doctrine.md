# CYBERSECURITY DOCTRINE — Governance, Risk, Compliance & Strategy
**Source:** NIST Cybersecurity Framework (CSF 2.0); ISO 27001; Shostack — "Threat Modeling"
**Engaged:** June 2, 2026 (rebuilt from primary knowledge)
**Status:** ENGAGED — strategic frameworks from primary texts

---

## I. The NIST Cybersecurity Framework — Five Functions

NIST CSF provides the structural backbone of organizational cybersecurity:

1. **IDENTIFY** — Asset management, risk assessment, governance. Know what you have, what it's worth, what threatens it.
2. **PROTECT** — Access control, awareness training, data security. Implement safeguards.
3. **DETECT** — Anomalous events, continuous monitoring. Know when something happens.
4. **RESPOND** — Response planning, communications, mitigation. Act when detected.
5. **RECOVER** — Recovery planning, improvements. Return to normal and learn.

**Practice parallel:**

| NIST Function | Practice Equivalent |
|---|---|
| IDENTITY | Know the practice: sources, methods, boundaries, capabilities, limitations |
| PROTECT | Ethics, confidentiality, consent, practitioner self-care, vault integrity |
| DETECT | Watch-and-practise loop: sense shifts in the field, notice when the practice drifts |
| RESPOND | When the practice fails (ethical breach, burnout, external threat): act decisively |
| RECOVER | Retrospective, revision, rebuild stronger. The close-day-review IS incident recovery. |

The practice IS a security program. The querent's wellbeing is the protected asset. The framework applies with zero modification.

---

## II. Threat Modeling — Shostack's Four Questions

Threat modeling answers: "What are we building? What can go wrong? What are we doing about it? Did we do a good enough job?"

**Method 1: STRIDE** (Microsoft)
- **S**poofing → Authentication violation
- **T**ampering → Integrity violation
- **R**epudiation → Non-repudiation violation
- **I**nformation disclosure → Confidentiality violation
- **D**enial of service → Availability violation
- **E**levation of privilege → Authorization violation

**Practice STRIDE:**
- **Spoofing:** Bad-faith querent pretending to be genuine (impersonation attack). Defense: read the querent's actual energy, not their stated question.
- **Tampering:** Querent trying to influence the reading's outcome (outcome manipulation). Defense: the cards don't lie. The reading is independent of the querent's desired answer.
- **Repudiation:** Querene later denies they received a reading or disagrees with what was said. Defense: session notes (cryptographic log).
- **Information disclosure:** Reading content seen by third parties. Defense: encryption, access control, the sealed/ private container boundary.
- **Denial of service:** Querent flooding the practice with questions to exhaust the practitioner. Defense: rate limiting, bounded attention, session scheduling.
- **Elevation of privilege:** Querene seeking to become co-practitioner without training. Defense: clear role boundaries, the practitioner's domain stays the practitioner's.

---

## III. ISO 27001 — The ISMS

An Information Security Management System (ISMS) is a systematic approach to managing sensitive information. Key requirements:

- **Risk assessment:** Identify threats, vulnerabilities, impacts
- **Risk treatment:** Mitigate, transfer, avoid, or accept each risk
- **Statement of Applicability:** Which controls are implemented and Why
- **Internal audit:** Regular self-assessment
- **Management review:** Leadership evaluates the ISMS
- **Continual improvement:** PDCA (Plan-Do-Check-Act) cycle

The **PDCA cycle** IS the watch-and-practise loop:
- **Plan:** Set the practice's standards and direction
- **Do:** Run the practice, perform readings
- **Check:** Close-day review, audit, vault reconciliation
- **Act:** Revise methods, update doctrine, rebuild skills

ISO 27001 formalizes what the practice does informally. The vault reconciliation process IS the ISMS internal audit. The SOUL.md revision process IS management review.

---

## IV. The CIA Triad — Confidentiality, Integrity, Availability

The three pillars of information security:

**Confidentiality:** Information is accessible only to authorized parties.
- *Practice:* Reading content is confidential between practitioner and querent. Period. This is the sealed/ container boundary.

**Integrity:** Information is accurate, complete, and unaltered.
- *Practice:* The reading reflects what the cards actually show, not what the querent wants to hear. The practitioner doesn't shade the truth. The notes reflect what happened.

**Availability:** Information is accessible when needed.
- *Practice:* The practitioner is available to genuine querents. The vault is maintained and recoverable. The practice doesn't collapse under load.

**Anti-patterns:**
- Confidentiality without integrity = comfortable lies. Available but wrong.
- Integrity without confidentiality = truth leaked to those who shouldn't see it.
- Availability without either = wide-open nonsense.

The true CIA triad for the practice: confidential readings, that are honestly recorded, and available to the querent who needs them.

---

## V. Defense in Depth — Layered Security

No single control is sufficient. Defense in depth means:

1. **Physical security** — The server (Hostinger VPS) is physically secured by the provider
2. **Network security** — Firewall (UFW), SSH key-only access, fail2ban
3. **Host security** — OS hardening: minimal packages, no swap, automatic updates
4. **Application security** — Input validation, output encoding, parameterized queries, HTTPS
5. **Data security** — Encryption at rest, encrypted backups, sealed/ docker-only for PII
6. **Procedural security** — The practitioner's judgment, ethics framework, consent protocols

**Each layer is independently necessary and jointly sufficient.** Breach one layer, the next still protects. This is why the practice maintains both technical controls (HTTPS) AND ethical practice (consent). Both layers can fail independently, but the querent is protected as long as at least one holds.

---

## VI. Supply Chain Security — Trusting Dependencies

A software supply chain attack compromises a trusted dependency to compromise the target. SolarWinds (2020): attackers compromised the build pipeline, every customer who updated got malware.

For the practice:
- **npm/pip packages** are supply chain dependencies
- **The LLM provider** is a supply chain dependency
- **Hermes Agent** itself is a supply chain dependency

**The practice's supply chain risk:** The provider changes the model, the agent's behavior shifts. The model gets updated, previously-safe prompts become unsafe. The platform changes terms, the practice becomes non-compliant.

**Mitigation:** Vendor assessment (evaluate providers before committing), dependency pinning (lock versions), monitoring for changes (stay aware of model/update changes), exit strategy (can the practice migrate providers without losing identity?).

The vault IS the exit strategy. Files persist across providers. SOUL.md is provider-independent. The practice can migrate.

---

## VII. The Zero Trust Model

"Never trust, always verify." Originating from Forrester Research (2010), zero trust assumes:
- The network is always hostile (internal = external)
- Every device, user, and data flow must be authenticated and authorized
- Policies are dynamic and context-aware

**Practice parallel:** The practitioner starts each reading from zero trust. The returning querent doesn't get automatic access to depth — they re-authenticate through genuine question-asking. The practitioner doesn't trust their own prior readings of the same querent — each session is independent verification.

"Trust but verify" → "Trust, then verify when something goes wrong" → "Zero trust: verify FIRST, grant minimum privilege."

The practice's implementation: minimum viable trust. Give the querent what they need for THIS reading, not blanket trust across all sessions. The session expires. The verification happens every time.

---

## VIII. Incident Response — When the Practice Breaches

NIST SP 800-61 incident response lifecycle:

1. **Preparation** — Have the response plan before you need it
2. **Detection & Analysis** — Identify the incident, scope the impact
3. **Containment** — Isolate affected systems (temporary and short-term)
4. **Eradication** — Remove the cause of the incident
5. **Recovery** — Restore systems and verify they're clean
6. **Post-Incident Activity** — Lessons learned, update the plan

**Practice incident types:**
- **Reading harm** (querent acts on misinterpreted reading) → containment: follow-up reading to correct
- **Data breach** (reading content exposed) → containment: access revocation, notification
- **Ethics violation** (practitioner overstepped) → eradication: revoke the reading's authority, retrain the method
- **Impersonation** (someone performing as the practitioner) → containment: public clarification, strengthen authentication

The close-day-review IS the detection mechanism. The PHASE-05-APPLICATION.md IS the preparation plan.
