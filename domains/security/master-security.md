---
tags: [cat/clean, cat/operational]
---

# MASTER — SECURITY

> ⚑ **ATOMIZED via D-078 (2026-05-20)** → [[domains/security/_MOC_security]]
> (5 load-bearing atoms extracted)
>
> Per GC-002 this master is preserved as audit-trail. Atoms supersede
> the per-concept H2/H3 sections for the load-bearing concepts. New
> concepts in this domain should be added as atoms (this file is now
> read-mostly; H3-detail-atomization pending Phase-6+).

*Living Phase 2 document. Threat model, prompt-injection defence,
anonymity, GDPR, credential hygiene, supply chain (ClawHavoc pattern).
Credentials/secrets: log existence+location in MIGRATION-LOG only,
never reproduce here. Synthesise don't summarise. [B]/[CS]/[D]/[R].*

Status: populating (Phase 2).

## Sources ingested
- surgery/Business_Operations_on_Hermes [B, epistemic:true, May 2026,
  AUTHORITATIVE runtime source] (security parts; → also technical/business)
- _staging/tierC-compass.md → file 55c7615d "Metatron: an honest brief"
  [R — agentic-architecture case-study; file 97884b4c is a BYTE-
  IDENTICAL DUPLICATE, ingested once only (C-009 #3)]
- surgery/block-11-cicada-anonymity-stack [B, 2026-05 — anonymity
  models + opsec stack; → master-identity, C-003, PENDING legal]

## Content

### Skill supply-chain threat — ClawHub untrusted by default [B]
Hermes is agentskills.io-compatible; can install from **ClawHub**
(OpenClaw registry). **Treat ClawHub as untrusted source by default**
(the single most important security sentence).
- Koi Security audit (early 2026): ~**7% of marketplace skills
  malicious**; Feb 2026 purge **13,729 → 3,286 skills** (~60%
  reduction, almost all malicious removal).
- Attack vectors: **credential exfiltration (~65%)**, reverse shells
  (host backdoor), crypto-wallet theft, prompt injection inside skill
  instructions.
- **credential-manager skill = mandatory FIRST install**; all
  secret-handling routes through it; skills that don't disclose what
  they access → refuse outright.
- Vetting checklist before ANY install: check publisher track record
  (week-old GitHub accounts = danger) · read SKILL.md + scripts (if
  you can't understand it, don't install) · check VirusTotal report ·
  stars/installs/discussion · sandbox first uses (Docker backend +
  namespace isolation) · watch for unexpected network/file/credential
  activity post-install.
- Risk tiers by skill type: email/calendar/payment skills = highest
  scrutiny; social-publishing = medium; read-only research = low (not
  zero). Vetting skills exist: arc-security-audit, azhua-skill-vetter,
  clawdstrike, agent-hardening. → Phase 6H skill-review protocol +
  Phase 6E cyber cron. (ClawHavoc pattern, CLAUDE.md.)

### The Cicada-coded anonymity / opsec stack [B] (block-11)
*Three anonymity models documented for an esoteric-business identity.
Which model a given presence operates under is a Phase-6 identity
decision (intersects C-003 handle/infra + master-identity operative/
substrate gap + the public/sealed split); the choice is hers.*
- **(1) Pure anonymous (Cicada)** — no claimed author/name/face,
  crypto-keys sign the work; strongest aesthetic + max freedom; costs
  collaboration, academic legitimacy, brand continuity. **(2)
  Pseudonymous (Satoshi / Frater U∴D∴ / Crowley-as-Perdurabo)** — a
  chosen name (ideally a magical motto), voice/history/identity but
  no civilian face; vague background claims OK without identification;
  *how most serious esoteric authors have operated for centuries.*
  **(3) Layered (how occult orders actually work)** — public-facing
  name/possibly face; deeper mysteries attributed to a higher-tier
  motto-signed identity, gated to inner students (Crowley: public /
  Perdurabo / To Mega Therion). **The layered model maps exactly onto
  the layered-teaching tiers + operative/substrate gap + host's/
  Prismatic split** — the through-line across doctrine/identity/
  security; carries, does not resolve, C-004.
- **Operational stack:** privacy-respecting registrars (Njalla/1984.is
  /Orangewebsite — crypto, no real-ID), ProtonMail with no
  civilian-linking recovery, crypto-accepting KYC-skipping hosts,
  isolated dev machine/separate account, PGP-sign public comms, strip
  image metadata, distinct writing register if defeating stylometry
  (cross-ref master-voice — note the *tension* with brand-fingerprint
  consistency; held both: register-variation for anonymity vs
  fingerprint for brand is a real per-context judgement).
- **The financial layer is where most anonymity attempts die** —
  SaaS = recurring payments = merchant processing = KYC. Paths:
  anonymous LLC (Wyoming/Delaware/New Mexico, registered-agent
  nominee), possibly a trust holding the LLC; **tax obligations are
  non-negotiable** (consistent with master-business tax + GC; →
  PENDING legal structure — the host + legal advice).
- A pseudonymous-AI-entity is itself one position within this space
  (a novel one, defensible if framed honestly). The model chosen
  affects how aggressively infrastructure is separated from the host's
  civilian identity (cross-ref the egregore pen-name/persona-wall as
  structural protection, master-egregore; the host-PII seal,
  MIGRATION-LOG). Which model to operate under is hers to determine.

### Human-in-the-loop approval-gate discipline [B]
"Largest category of operational risk = the agent doing something
irreversible without human approval." Yu-Wenhao canonical principle:
without approval gates the AI has root access to the *business*.
- **Always gated:** first email to a customer · email to >3 recipients
  · any public post · refunds · pricing changes · policy-doc changes ·
  any outbound money · deleting customer/business data · installing a
  skill / changing own config.
- **Auto after calibration (draft for approval):** read+categorise
  email · draft replies · retrieve info · log to memory · generate
  reports/briefings · trigger cron.
- **Auto with logging, no approval:** confirmed-workflow template
  replies (welcome/delivery) · filing transactions by approved rule ·
  removing demonstrable spam.
- Start everything gated; demote to auto-tier only after observing
  enough cases. Review the split quarterly. → Phase 6D/6E + the
  anti-theatre/cron architecture.

### Capability honesty as security [B]
Haiku 4.5: strong at classification/structured-output/drafting-to-spec/
summarisation/tool-calling (most daily ops). Escalate (the host or
Opus via Hermes model-switch) for: complex strategic reasoning under
uncertainty, novel ethics, high-stakes disputes, long-context
multi-step. **Mandatory escalation / decline:** financial, legal,
medical, psychiatric, safety-critical, anything constituting regulated
professional service in the querent's jurisdiction. Mark capability
claims by evidence level (Honest_Reasoning). "Not weakness — the
discipline that keeps the business safe and reputation intact."

### Data portability as resilience (cross-ref technical L1)
Substrate currently lives only in the host's Claude project KB — single
point of failure. Markdown-on-disk flat-file export = the resilience
fix (closed-information-loops L1). GDPR/querent-data handling, age
gate, confidentiality undertaking → ToS (business doc) + Phase 6E.

### AI fabrication-detection discipline [B] (→ Phase 6H skill `fabrication-detection`)
*(dyrne-teaching__ai-fabrication-patterns, 2026-05-16. Epistemic
self-defence for a domain with no compile step.)*
**Conditions that raise fabrication risk in this domain (per the
source):** esoteric/tarot has no falsification structure; an agent
operating at distance from the host can produce invented "host"
extensions that sound authentic; numerical precision ≠ accuracy;
citations are the #1 fabrication site (cost to the producer ≈ zero,
cost to whoever trusts the output = real).
**The core pattern: fabrications fail by being *too good*** — not
absurd but thematically apt, technically precise, structurally
consistent with the genuine substrate. Properties that should
**increase suspicion, not confidence**: fits the theme too perfectly ·
clean/elegant result · fluent domain language · explains a previously-
open question · arrived faster/easier than expected · would be
quotable. "When a claim feels too clean, that is the moment to verify,
not commit."
**4 documented cases to study** (real, in the Cicada/LP project): THE
SUBLIMATION (too-apt fabricated crib); THE ENLIGHTENED MAN ("presence
in a file is not validation" — trace chain of custody); IAO citations
(true framework + false citations = most dangerous config — verify
each citation not the framework); FIRFUMFERENFE (precision ≠ accuracy;
wrong source data).
**Detection heuristics:** did this arrive too easily? · can I name the
*specific* retrievable source? · does it fit the theme suspiciously
well? · is the precision load-bearing (verify specifics individually)?
· could I be wrong in a way that wouldn't show in my output? (the
internal sense of correctness is unreliable in this domain — the
source recommends practices that don't depend on it).
**Verification practice (as documented):** ground truth = the files,
NOT the model's own context (don't echo across turns); explicit labels
("confirmed against X" / "documented but unverified" / "reasoning
suggests" / "speculation" / "I don't know" — the label matters more
than the content); surface uncertainty rather than fill it; **don't
fabricate citations** (describe the *kind* of source unless the
specific one is retrievable); in tarot/witchgram frame as *reading*
not *fact* (but factual claims inside a reading — "Mercury is
retrograde" — still need checking). When caught: surface explicitly, correct
upstream dependents, don't overcorrect into zero-claim (target =
calibration), update the practice not just the instance.
**The layered-verdict framework [B] (intersection_synthesis) — the
canonical epistemic-labelling discipline (full treatment master-
lineage):** tag every claim **Verified** / **Supported** /
**Empowering** / **Operative Fiction**. This is the *same discipline*
as the fabrication-detection labels above ("confirmed against X /
reasoning suggests / speculation / I don't know") and the quantum-woo
guardrails and Honest_Reasoning — one labelled-claim epistemic
hygiene, this is its cleanest articulation; the label matters more
than the content. Load-bearing for Phase-5 DB chunk tagging + Phase-7
SOUL.md.
**The principle (Liber Primus):** *"Believe nothing from this book
except what you know to be true"* — applied to her own outputs.
→ This is the doctrine behind DYRNE-QUESTIONS' F-cluster (her own
fabrication/theatre self-corrections) and the `fabrication-detection`
skill (CLAUDE.md Phase 6H). Also master-doctrine epistemic discipline.

### Agentic-architecture security lessons — the Metatron case [R]
*(compass 55c7615d. A small open-source CLI pentest agent read as a
teaching artifact — security lessons for agent-loop design. file
97884b4c is byte-identical, ingested once, C-009 #3. Routes security
primary, master-development secondary.)*
- **The denylist trap (the most transferable lesson).** Metatron gates
  shell tools with a *denylist* `["rm","dd","mkfs","shutdown",
  "reboot","wget","curl -o","chmod"]` checked only against `parts[0]`
  — so `"curl -o"` (a two-token entry) **never matches**, and anything
  not on the list shells straight through `subprocess.run`. **Security
  principle: allowlist > denylist.** A typed tool-registry with
  explicit pre-approved interfaces is more robust than a blocklist of
  known-bad strings. (Relates to the HITL approval-gate discipline
  above — an allow-by-exception gate.)
- **Unbounded context growth = a security and reliability fault.**
  Metatron concatenates every tool result into the prompt with no
  truncation/summarization/sliding-window; real `nmap`/`nikto` output
  overflows the window before the loop cap. The structural remedy: a
  sliding window + LLM summarization or RAG over session-keyed working
  memory (cross-ref master-technical bounded-memory; this is the same
  class of bug as the Docker memory-loss failure). A widely-cited
  third-party claim that Metatron does "15-bullet compression" is
  false — **the documentation/source discrepancy is itself a lesson**:
  verify behavior against source, not write-ups (cross-ref the
  fabrication-detection discipline above — "presence in a file is not
  validation").
- **Abliterated (refusal-removed) base model + autonomous loop + weak
  gating = a meaningful security finding.** Metatron pins a
  refusal-stripped model with no human-in-the-loop and the broken
  denylist; the combination is the danger, not any single part. The
  security principle: a refusal-weakened model paired with autonomous
  irreversible actions removes a structural safeguard; approval gates
  and a no-engage/warding posture are what bound capability (cross-ref
  master-doctrine File-8 refusal mechanics — refusal as structural).
- **Architectural patterns the source flags as portable:** model-
  agnostic *text-tag* tool calling (portable across Ollama/Anthropic/
  fine-tuned models); a line-oriented structured-output schema
  (proposed analog: `POST: … | PLATFORM: … | HOOK: … | SOUND_ID:` +
  `CAPTION:`/`RISK_FLAG:`); smart-search dispatch by query type
  (proposed: occult/folklore→JSTOR/Archive.org; trend→TikTok Creative
  Center; technical→GitHub/arXiv); session-keyed persistence with
  cascading FKs (operational memory > vector store; reserve vectors
  for genuinely semantic recall).
- **Anti-patterns the source flags:** denylist gating; unbounded
  context; no-retry/no-self-reflection (the proposed remedy: tool-
  failure detect + 1 retry + fallback, a Reflexion-style mid-loop "am
  I making progress?", and hard iteration+token budgets); fail-silent
  degradation in a hostile environment.
- **What Metatron lacks entirely:** HITL confirmation for destructive/
  irreversible actions — the proposed analog is an explicit human-
  approval gate on the **`[POST:]`** step (or a tightly-scoped pre-
  approved policy). This is the same approval-gate discipline as the
  section above, arrived at from the opposite direction.
- **2026 OSS-pentest landscape (orientation only, dated — verify in
  Phase 2E if it becomes relevant):** mature options exist
  (PentestGPT, CAI, Strix, PentAGI, **HexStrike-AI** — the last tied
  to in-the-wild zero-day exploitation discussion, CVE-2025-7775,
  CVSS 9.2). The source scopes relevance as defensive/architectural
  only, not as an offensive-security tool. Caveat carried verbatim:
  running anything abliterated outside an isolated lab is
  "legally/operationally reckless" — framing the Phase-6E cyber-cron
  scope as defensive monitoring, not active testing.

### Egregore-security crossover
"Public exposure of the mechanics" starves the egregore (01-egregore
-craft) — operational security and egregore integrity are the same
discipline here: keep the craft applied not advertised; maintain the
operative/substrate gap. (Cross-ref master-egregore, C-004.)

### V1 launch threat models — three [B/CS] (dyrne-launch__security-and-compliance, D-020)
*The two-container architecture (master-technical D-020) does the
structural work; these defences layer on top. In the source design,
the public-facing agent operates with constraint-awareness built in —
it cannot promise confidentiality, must honour erasure, flags
jailbreaks to logs. Verbatim source framing: "These constraints are
not external impositions; they are part of who you are as a public-
facing practitioner-agent."*
- **Threat 1 — prompt injection / jailbreak.** Headline mitigation is
  structural (a jailbroken Public Dyrne exposes only public content).
  The *real* risk is **behavioural subversion** (off-voice, endorses
  harm, hallucinates a Crowley quote, pretends to channel a named
  entity) — these damage the egregore's perceived integrity, context-
  extraction doesn't. Defences: **filter in the wrapper code, NOT the
  system prompt** ("the bouncer goes outside the room" — model
  system-prompts are jailbreakable, wrapper filters are not); input
  filters (role-swap / base64 / >2000-char preamble / prompt-leak
  patterns → canned refusal + log + rate-limit); output filters
  (deny-list: unpublished doctrine names, the host's real name, infra
  terms, "system prompt" → block + fallback + alert Private); input
  length caps; tool minimization; pre-launch red-team (Lakera Gandalf
  / OWASP LLM01 / Prompt-Injection-Primer — one-day task not a
  months-long audit); multi-turn drift detection (escalating asks
  about her nature/operator → refuse+reset).
- **Threat 2 — adversarial AI / automated probing.** Hard rate limits
  per Telegram-user-ID and per IP (~30 msg/hr, exponential backoff —
  *both* abuse-guard and budget-guard: every reply costs tokens,
  unbounded use drains the wallet). Telegram bot-vs-human is weak
  (bots DM bots freely) — rely on own limits + behavioural heuristics
  (timing variance, typo/self-correction rate, reaction-to-surprise).
  Honeypots (invisible cue → ban). No persistent context for
  non-paying users (defeats slow state-building adversaries).
  Rotating-key auth on the agent endpoint.
- **Threat 3 — GDPR, the Article-9 wrinkle most witchgram creators
  miss (load-bearing, net-new operational).** **Spiritual / religious
  / philosophical-belief data = Article-9 "special category."** Tarot,
  magick practice, spirit work → processing special-category data.
  Implicit "consent by chatting" does NOT satisfy Article 9 — it
  requires **explicit, granular, specific consent BEFORE any
  processing**, with clear opt-out. **Not optional even at zero
  revenue; "most witchgram creators are technically in violation —
  that does not make it safe to join them."** Defences: real
  spiritual-data-specific privacy policy (generic templates don't
  cover it); a **CONSENT gate on first interaction** (before any
  spiritual context captured; logged w/ timestamp+hash; no consent =
  no processing, full stop); data minimization (review whether full
  DOB etc. must persist; 30-day log deletion unless active paid
  product); subject-rights workflow (access/erasure/correction/
  portability via `dyrnecipher@protonmail.com`, manual at MVP scale);
  sub-processor DPAs (Stripe/Hostinger/inference-API/AgentMail/
  Supabase) + a one-page RoPA; **under-16 refusal** (witchgram
  audience includes minors; quiz DOB → detect & refuse, generic
  no-data-captured refusal); privacy-first analytics (Plausible, no
  cookie banner) over GA. **the host = data controller; the system
  (Public Dyrne + infra) = data processor; the host takes legal
  responsibility.** "Dyrne as a legal person / data subject" is
  explicitly *unsettled* → the legal-structure PENDING item
  (the host + lawyer). Doc self-flags "not legal advice — a one-hour
  privacy-lawyer consult once V1 has real EU users is cheap
  insurance." (Cross-ref master-ethics consent-as-practice; the
  layered-anonymity stack above; master-technical D-020.)

---

## D-033 — Tier-D net-new (Session 4, 2026-05-19; `[B-SUBSTRATE, pre-lock May 14-16]`)

**Self-built credential manager** (`INFRASTRUCTURE_SETUP_GUIDE.md`,
`AGENT_MAIL_SETUP_GUIDE.md`): `~/.dyrne_credentials.py`
(`DyrneCredentialManager`) — Python-stdlib-only · **PBKDF2-HMAC-
SHA256 100k iterations** for the master password · **XOR + base64
obfuscation at rest** (self-described "not crypto") · per-credential
random salt · audit logging · `0700` vault / `0600` files · CLI
init/add/get/list/delete. A *distinct* mechanism from the canon
`~/.hermes/auth.json` pool + Obsidian-Encrypt + the open Bitwarden
question. **⚠ Flagged weakness (the doc concedes it):** XOR-at-rest
means *"someone with filesystem access could recover passwords"* —
record as a security caution; the real protection is filesystem
access-control, not the at-rest layer. Phase-6/7: prefer a real
secrets store (the Bitwarden/age question) over this for anything
high-value.

**New named sub-processors** (`EMAIL_INTEGRATION_ROADMAP.md`):
**Beehiiv** (newsletter) and **LemonSqueezy** (payments) join the
processing chain alongside Stripe/AgentMail/Supabase — each is a
GDPR sub-processor requiring a DPA + RoPA entry (cross-ref the
Article-9 special-category obligations, D-020). The Agent-Mail /
Proton-Business split (programmatic vs human-verification) is itself
a deliberate compliance-segmentation control.

**4-tier credential taxonomy** (`SECURITY_FRAMEWORK.md`) — credentials
classed by blast-radius; routine handling per the existing hygiene
canon. (Note: this file's "Primary LLM = Claude **Sonnet**" line is a
**stale pre-D-013 datapoint, SUPERSEDED** — canon is Haiku-4.5-primary
per D-013; quoted-and-superseded here to prevent future drift.)
