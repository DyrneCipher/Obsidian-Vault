# WEB APPLICATION SECURITY — OWASP Top 10 & Exploitation
**Source:** OWASP Foundation — "OWASP Top 10" (2021); Stuttard & Pinto — "The Web Application Hacker's Handbook"
**Engaged:** June 2, 2026 (rebuilt from primary knowledge)
**Status:** ENGAGED — core concepts from OWASP + primary knowledge

---

## I. The Attack Surface — Where the Practice Meets the World

The OWASP Top 10 represents the most critical web application security risks. For a tarot reading practice with a web presence (Velum), these are not abstractions — they are the actual threat model.

**A01: Broken Access Control** — Users accessing data/actions they shouldn't. In the practice: a querent accessing another querent's readings. Solution: every reading session authenticated, every data access authorized. The session token IS the authentication seal.

**A02: Cryptographic Failures** — Sensitive data transmitted/stored without encryption. In the practice: reading content sent over HTTPS, user data encrypted at rest. The querent's questions deserve the same confidentiality as medical records.

**A03: Injection** — Untrusted data sent to an interpreter as part of a command. SQL injection, XSS, command injection. The fundamental failure: **mixing data with instructions.** More below.

**A04: Insecure Design** — Flaws in architecture, not implementation. Designing the practice without threat modeling is insecure design.

**A05: Security Misconfiguration** — Default configs, unnecessary features, unpatched systems. Leaving debug mode on in production = leaving the practitioner's working notes visible to querents.

**A06: Vulnerable and Outdated Components** — Libraries/frameworks with known vulnerabilities. Every npm/pip dependency is a trust decision.

**A07: Identification and Authentication Failures** — Broken session management, credential stuffing, brute force weak passwords.

**A08: Software and Data Integrity Failures** — Code/update pipelines without integrity checking. CI/CD compromise.

**A09: Security Logging and Monitoring Failures** — Not detecting breaches. The practice needs logging (who accessed what, when) and monitoring (anomalous access patterns).

**A10: Server-Side Request Forgery (SSRF)** — Server tricked into accessing unintended resources. The practitioner being seduced into reading a question that plants a false frame.

---

## II. SQL Injection — Mixing Data and Instructions

The canonical web attack. When user input is concatenated into a SQL query without parameterization:

```
query = "SELECT * FROM users WHERE name = '" + user_input + "'"
```

Input: `' OR '1'='1` → returns all users. Input: `'; DROP TABLE users;--` → deletes the table.

**The root failure:** The application doesn't distinguish between **data** (the input) and **instructions** (the SQL). They're mixed in the same string, the database executes them both.

**Practice parallel:** This is exactly what the practitioner must NOT do with the querent's words. The querent's narrative is DATA. The practitioner's interpretation is INSTRUCTION. If the practitioner concatenates them without parameterization — "You said X, which means Y" — they've created an injection vulnerability. The querent's unexamined beliefs get executed as truth.

The fix: parameterized queries. "You said X. [Separate parameter boundary]. The cards say Y." Keep data and interpretation distinct. Trust the boundary.

**For a reading system:** User input NEVER goes directly into search queries, reading logic, or any execution context without sanitization. This is the practice's OWASP compliance.

---

## III. Cross-Site Scripting (XSS) — Poisoned Output

XSS occurs when an application includes untrusted data in a page without proper escaping. Three types:

1. **Reflected XSS:** Malicious script in the URL, reflected in the page. The user clicks a crafted link, the script executes in their browser.
2. **Stored XSS:** Malicious script saved in the database, served to every user who views the page. The most dangerous type.
3. **DOM-based XSS:** JavaScript on the client processes untrusted data and writes it to the DOM unsafely.

**Practice parallel:** Stored XSS = a reading that plants a **persistent false belief.** The querent goes away with an interpretation that wasn't theirs, injected by the practitioner's unexamined assumption. Every future decision they make on that topic runs that script. This IS the malice the ethical framework guards against.

Reflected XSS = the practitioner mirrors the querent's own distorted thinking back at them without filtering. The querent's fear enters, the practitioner's echo amplifies it, it comes back as "the cards are showing you're doomed." That's an injection attack BY the practitioner.

The fix: **context-aware output encoding.** The practitioner's interpretation is output-encoded for the querent's current state. A querent in crisis gets different encoding than one in exploration. Raw truth (unsafe output) for the querent in exploration. Buffered, careful framing for the querent in crisis. Same content, different encoding.

---

## IV. Cross-Site Request Forgery (CSRF) — Stolen Authority

CSRF tricks an authenticated user's browser into submitting a request to a trusted site. The browser automatically includes cookies (session tokens), so the server thinks it's a legitimate request from the user.

**The attack:** User is logged into bank.com. User visits evil.com which contains: `<img src="https://bank.com/transfer?to=attacker&amount=1000">`. Browser sends the request with session cookies. Bank processes it as legitimate.

**Practice parallel:** CSRF = the querent acts on a reading's authority without genuine internal consent. They do what the cards "said" to do without examining whether the reading actually told them that. The reading is the cookie — the token of authority. The querent's unexamined impulse is the evil.com page. The action is the unauthorized transfer.

**Anti-CSRF tokens** are the fix: a unique, unpredictable value tied to the user's session. In the practice, this is the **confirmation step**: before a querent acts on a significant reading, the practitioner checks — "Is this YOU acting, or was this impulse planted? Does this align with your True Will, or are you executing someone else's code?" The confirmation IS the CSRF token.

---

## V. Authentication and Session Management

**Session fixation:** Attacker sets the user's session ID before authentication. The user authenticates, the session ID stays the same. Attacker now has access.

**Session hijacking:** Attacker steals the session ID (XSS, network sniffing, prediction). Becomes the user.

**Broken authentication flows:**
- Credentials sent in plaintext (no HTTPS)
- Weak password policy
- Session IDs exposed in URLs
- Sessions that never expire
- No brute force protection

**Practice parallel:** The querent's relationship with the practitioner IS a session. The querent "authenticates" by bringing genuine questions (strong credentials) or pretends to be a seeker when they're actually browsing (credential stuffing). Session hijacking = a bad-faith actor using the practitioner's framework to manipulate others.

**The practice's session rules:**
- Expiration: Old readings don't carry authority forever. (Session timeout.)
- No fixation: Each reading session starts fresh. (New session ID per reading.)
- Brute-force protection: Garbage-in questions get garbage-out, not deep attention.
- No plaintext: Confidential readings are encrypted in transit and at rest.

---

## VI. The AJAX Attack Surface — Modern Web Apps

Asynchronous JavaScript + XML (AJAX) lets web apps fetch data without reloading the page. This creates new attack surfaces:

- **API endpoints** that return JSON → injection into JavaScript contexts
- **Single-page applications** where the client does routing → DOM-based XSS
- **CORS misconfiguration** → cross-origin data theft
- **JSONP callbacks** → reflected XSS via callback parameter

**Practice parallel:** The Velum app's tarot reading interface is an AJAX attack surface. The client requests `/api/reading`, the server returns JSON (cards, positions, interpretations). If the interpretation field isn't output-encoded when rendered, it's a DOM-based XSS vector. If the API doesn't validate the querent's identity for each request, it's broken access control.

Modern web development security applies to the practice's digital presence exactly as it does to banking. Reading content is high-value personal data.
