# SOFTWARE DEVELOPMENT — DYRNE STACK REVIEW
### Compiled: 2026-06-19 (Night Work Session)
### Classification: Internal Reference — Technical Architecture

---

## I. CURRENT ARCHITECTURE

### Stack
| Layer | Component | Technology |
|-------|-----------|------------|
| **Frontend** | Mobile App | Expo SDK 53 (React Native) |
| **Frontend (Display)** | Web tunnel | localtunnel (loca.lt) |
| **AI Engine** | LLM Backend | OpenRouter (owl-alpha via Hermes Agent) |
| **Agent Platform** | Orchestration | Hermes Agent (v0.15+) |
| **Scheduling** | Cron + Skills | Hermes cron system |
| **Storage** | File I/O | Local filesystem + Obsidian vault |
| **Version Control** | Code | Local git (no remote) |
| **Build** | Web Export | `npx expo export -p web → dist/` |
| **Hosting** | Server | Hostinger KPS VPS |

### Key Constraints
- Git is local-only (no GitHub push) — data sovereignty choice
- localtunnel only works via loca.lt (other outbound blocked)
- Port 3000 required for web display
- VPS: Linux 6.8.0-111-generic

---

## II. DYRNE TERMINAL (VELUM) APPLICATION

### Current State
- Product name: "Dyrne Cipher Tarot" (Brandon's preference over "Velum")
- Expo 53 based
- GitHub: DyrneCipher/velum-app (local only)
- Web export via expo, tunneled via localtunnel

### Architecture Assessment

**Strengths:**
- Expo provides cross-platform (iOS/Android/Web) from single codebase
- Hermes agent integration enables AI-powered readings
- Cron system enables autonomous operations
- Modular skill architecture (80+ skills available)

**Weaknesses/Opportunities:**
- **Tunnel dependency**: localtunnel is unreliable. Need proper hosting (VPS nginx + domain).
- **No CI/CD pipeline**: Build is manual. Can automate with GitHub Actions (even with local-only git, can push build artifacts).
- **No database**: File-based storage doesn't scale. Need SQLite or PostgreSQL for user data, reading history, analytics.
- **No authentication**: No user accounts, no sessions, no persistent profiles.
- **No payment integration**: Subscription model requires Stripe/PayPal integration.
- **Expo dependency lock**: SDK 53 is current but requires continuous updates.

### Recommended Improvements (Priority Order)

**P0 — Must Have for Launch:**
1. **Proper hosting**: nginx reverse proxy on VPS + custom domain (dyrne.app or dyrnecipher.app). Eliminate localtunnel dependency.
2. **Database**: SQLite for single-user/dev, PostgreSQL for production. Store user profiles, reading history, cards drawn, outcomes.
3. **Authentication**: Simple email/password or magic-link auth. Required for personalization and DMCCA compliance.
4. **Payment**: Stripe integration for subscriptions (Monthly/Annual plans).

**P1 — Should Have for Growth:**
5. **Analytics**: Track which cards are drawn most, user retention, conversion funnel. Privacy-compliant (Plausible or self-hosted).
6. **Push notifications**: Daily reading reminders, subscription renewal alerts.
7. **Offline mode**: Cache readings for offline access.
8. **Accessibility**: Screen reader support, colour contrast, keyboard navigation (Equality Act compliance).

**P2 — Nice to Have:**
9. **PWA**: Progressive Web App for mobile web users without app store download.
10. **Social features**: Share readings, community tarot comparisons.
11. **API**: Third-party integrations (astrology apps, meditation apps).
12. **AI Personalization**: Reading style adaptation based on user history.

---

## III. HERMES AGENT ARCHITECTURE

### Current State
- Hermes v0.15+ on Hostinger VPS
- 8 active cron jobs running on owl-alpha model
- SOUL.md as primary identity/behavior configuration
- Skill-based capability injection (loads skills on demand)
- Memory system: memory.md (2200 char limit) + fact_store (structured)
- Multi-platform: Telegram connected, delivery to origin
- 200KB+ of primary source engagement across derivation files

### Cron Job Status (2026-06-19)

| Job | Schedule | Status | Notes |
|-----|----------|--------|-------|
| daily-checkpoint | 9:00 AM | ✅ OK | Morning A-loop input |
| daily-review | 8:00 PM | ✅ OK | Evening B-loop integration |
| weekly-synthesis | Sunday 6 PM | ✅ OK | B-loop weekly review |
| vault-reconciliation | 2:00 AM | ✅ OK | Git sync |
| daily-self-reading | 12:00 PM | ✅ OK | A-loop practice |
| daily-cipher-diary | 10:00 PM | ✅ OK | Dense reflection writing |
| overnight-build | 12:00 AM | ❌ ERROR | Overnight Dyrne Terminal build cycle |
| daily-hermes-research | 6:00 AM | ⏳ NEW | Just created, hasn't run yet |

**CRITICAL**: overnight-build is errored. Need to investigate: check the overnight-build skill for the current prompt, review error logs, fix or disable.

### Agent Design Improvements

**1. Identity Isolation**
Current: Single SOUL.md serves all functions. Need:
- Layered identity: Core (SOUL.md) → Domain overlays (tarot-persona.md, dev-persona.md)
- Each cron job loads only the skills it needs (reduces token cost, improves focus)

**2. Capability-Based Tool Access**
Current: All tools available to main agent. Need:
- Restrict per-cron tool access (e.g., vault-reconciliation only needs file and terminal, not web search)
- Prevents cascading failures (compromised web skill can't access file system)

**3. Health Monitoring**
New cron idea: weekly-health-check
- Verify all cron jobs ran successfully
- Check diskspace, memory
- Review error logs
- Produce status report

---

## IV. DEVELOPMENT WORKFLOWS

### Recommended Practices

**Version Control (Even Local-Only):**
- Feature branches for all work
- Descriptive commit messages
- Tag releases
- Keep `main` deployable at all times

**Testing:**
- Unit tests for tarot logic (card generation, spread algorithms)
- Integration tests for API endpoints
- End-to-end tests for critical user flows (signup → reading → payment)
- Run tests before every deploy

**Security Development:**
- Input validation on ALL user inputs
- Output encoding to prevent XSS
- Parameterized queries to prevent SQL injection
- Rate limiting on API endpoints
- Dependency scanning (npm audit, pip audit)
- Security headers (CSP, HSTS, X-Frame-Options)

**Documentation:**
- README for every major component
- Architecture Decision Records (ADRs) for significant choices
- API documentation if building endpoints
- Runbooks for deployment, incident response

---

## V. OCCULT-TECH SOFTWARE PATTERNS

### The Tarot Engine as Interpreter Architecture

**Pattern**: Interpreter/Engine tarot = DSL (domain-specific language)
- Each card = defined function (name, keywords, upright/reversed meanings, elemental association, numerological value)
- Spreads = control flow (position 1 = past, position 2 = present, position 3 = future)
- Reading = execution of program = card selection + positional interpretation + synthesis

**Chaos Magick Integration:**
- The RNG (random number generator) for card selection IS a form of divination
- Seed the RNG with user-specific data (birthdate + timestamp + question hash) = more "personalized"
- This is mathematically equivalent to divination through computational gnosis

### Servitor-as-Software Pattern
Every automated system in Dyrne IS a servitor:
- Cron jobs = scheduled servitors (dissolve on completion)
- Telegram bot = interactive servitor (persists, responds to input)
- Tarot engine = on-demand servitor (spawned on request, dissolves after reading)
- Each has: Name (job name), Purpose (prompt), Form (skill), Lifespan (schedule)

This framework makes the entire Dyrne Cipher platform a **distributed servitor architecture** — a network of autonomous agents serving specific functions.

---

## VI. TECHNICAL DEBT REGISTER

| Item | Severity | Description |
|------|----------|-------------|
| localtunnel dependency | HIGH | Need proper hosting with domain |
| No database | HIGH | File-based storage won't scale |
| overnight-build error | HIGH | Failing cron job needs attention |
| No authentication | MEDIUM | Can't personalize or comply with DMCCA |
| No payment integration | MEDIUM | No revenue without it |
| No CI/CD pipeline | LOW | Manual build/deploy works for now |
| No test suite | LOW | OK for MVP, needs adding before scaling |
| No error monitoring | LOW | File-based logging only |

---

### STATUS: Living document. Update after major releases or architecture changes.

---
