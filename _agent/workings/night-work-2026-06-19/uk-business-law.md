# UK BUSINESS LAW — RELEVANT TO DYRNE CIPHER TAROT
### Compiled: 2026-06-19 (Night Work Session)
### Classification: Internal Reference — Legal/Regulatory

> **DISCLAIMER**: This is research notes for operational awareness, NOT legal advice. Consult a qualified UK solicitor before making legal decisions.

---

## I. KEY LEGISLATION OVERVIEW

| Law | Relevance to Dyrne | Status |
|-----|-------------------|--------|
| UK GDPR + DPA 2018 | Data protection for user accounts, readings, analytics | Active |
| Digital Markets, Competition and Consumers Act 2024 (DMCCA) | Consumer protection, subscription rules, fake reviews | Active (major provisions from Jan/Apr 2025) |
| Computer Misuse Act 1990 | Security research boundaries, API access | Active |
| NIS Regulations 2018 | Cybersecurity obligations if scaling to essential service | Active (expanding via Bill) |
| Electronic Commerce Regulations 2002 | Online service provider obligations | Active |
| Consumer Rights Act 2015 | Digital content rights, refunds | Active |
| Online Safety Act 2023 | Content moderation (if UGC features) | Active (rolling implementation) |
| Equality Act 2010 | Digital accessibility requirements | Active |
| Telecommunications (Security) Act 2021 | If handling telecommunications data | Active |
| Companies Act 2006 | Corporate governance if incorporated | Active |
| Bribery Act 2010 | Business conduct | Active |

---

## II. DATA PROTECTION — UK GDPR + DPA 2018

### Core Obligations
1. **Lawful basis for processing**: Must have one of 6 legal bases (consent, contract, legal obligation, vital interests, public task, legitimate interests)
   - For tarot app: most likely **consent** (account creation) + **contract** (delivering readings)
   - For analytics: **legitimate interests** or **consent** depending on invasiveness

2. **Transparency**: Privacy notice must explain:
   - What data you collect
   - Why you collect it
   - How long you keep it
   - Who you share it with
   - User rights (access, deletion, portability, correction)

3. **Data minimization**: Only collect what's necessary. Don't collect location data if it's not needed for the reading.

4. **Storage limitation**: Delete data when no longer needed. Set retention periods. Tarot readings: 30 days? 90? Define it and enforce it.

5. **Security**: "Appropriate technical and organisational measures" — encryption at rest and in transit, access controls, regular security testing.

6. **Data Subject Rights**: Users can request:
   - Access to their data (Subject Access Request)
   - Deletion ("right to be forgotten")
   - Correction of inaccurate data
   - Data portability (export in machine-readable format)
   - Objection to processing

### Data Protection Impact Assessment (DPIA)
Required if processing is "high risk" — profiling, large-scale processing, vulnerable data. An AI tarot system that builds psychological profiles of users likely **requires a DPIA**.

### ICO Registration
If Dyrne is processing personal data, **must register with the ICO** and pay the data protection fee (tier 1: £40/year for micro-organisations with turnover under £632,000, or tier 2: £60/year for small controllers).

### Cross-Border Data Transfer
- No UK data localization requirement
- International transfers allowed via: adequacy decisions, UK Extension to EU-US Data Privacy Framework ("data bridge"), Standard Contractual Clauses (SCCs)
- If using US cloud providers (AWS, GCP, Azure): ensure proper transfer mechanism is in place

---

## III. CONSUMER PROTECTION — DMCCA 2024 (ENFORCED APRIL 2025)

This is the **biggest recent change** and the one most likely to catch Dyrne off guard.

### Fines: Up to 10% of global turnover or £300,000 (whichever is HIGHER)
CMA can enforce **without court proceedings**.

### 5 Key Changes

**1. Ban on Fake/Misleading Reviews**
- Cannot commission or submit fake reviews
- Must verify all reviews are from genuine customers
- Must disclose if reviews are moderated (and how)
- False green claims also covered ("eco-friendly" without evidence)
- **Action**: If Dyrne has reviews, implement verification, document moderation process

**2. All Material Information Must Be Provided**
In any "invitation to purchase" (which includes app store listings, ads, social media posts):
- Trader's identity
- Product's main characteristics
- Cancellation/withdrawal rights
- **Total price** including all additional costs
- **Omission is now automatically unfair** — no need to prove consumer was harmed
- **Action**: Review all marketing material for completeness

**3. Drip Pricing Prohibited**
- Cannot advertise one price then add mandatory fees later
- All mandatory costs (delivery, booking, tax) must be in the **upfront price**
- "Headline price" + non-optional costs added later = automatically unfair
- **Action**: Display total price everywhere — no surprise charges

**4. Subscription Protections**
If Dyrne uses subscription model:
- Clear "key" and "full" pre-contract information
- **14-day cooling-off period** from contract entry, trial ending, or renewal committing 12+ months
- Easy termination (if signed up online, must be able to cancel online)
- Renewal reminders before auto-renewal
- Overpayment refunds
- Post-contract notices
- **Action**: Full compliance audit if subscription model exists

**5. CMA Direct Enforcement Powers**
- CMA can fine directly without court order
- Track record: £99M (Advanz Pharma), £60M (construction bid rigging), £4M (media freelancer pay collusion)
- **Action**: Assume enforcement is aggressive and well-resourced

---

## IV. E-COMMERCE SPECIFIC OBLIGATIONS

### Electronic Commerce Regulations 2002 + Consumer Contracts Regulations 2013

**Information Requirements (before purchase):**
- Business name, geographic address, email
- Price (inclusive of tax and delivery)
- Technical steps to place order (the order flow)
- Whether the contract will be filed/stored
- Languages offered
- Any applicable codes of conduct
- If applicable: duration of contract, minimum term

**Contract Formation:**
- Acknowledge order without undue delay (email confirmation)
- Provide contract terms in durable medium (email, downloadable)
- Record the order and make it accessible

**Digital Content Specific Rules (Consumer Rights Act 2015):**
- Digital content must be: of satisfactory quality, fit for purpose, as described
- If bought with tangible media (like a disc), full consumer rights apply
- If downloaded/streamed: right to repair or replacement if faulty; if not possible within reasonable time, right to price reduction
- **Exclusion**: Consumer can bypass these rights if they agree to accept content that doesn't meet standards AND confirm understanding — but this is heavily constrained

### Right of Withdrawal
- Consumers have **14 days** to withdraw from a distance contract without giving reason
- For digital content: right lost if consumer has consented to performance during the 14-day period AND acknowledged losing the withdrawal right
- **Action**: Implement withdrawal acknowledgment in onboarding flow

---

## V. EQUALITY ACT 2010 — DIGITAL ACCESSIBILITY

### Reasonable Adjustments
Digital services must be accessible to disabled users. This includes:
- Screen reader compatibility
- Sufficient colour contrast
- Keyboard navigation
- Alternative text for images
- Clear, simple language

### Tarot-Specific Consideration
The visual nature of tarot requires careful accessibility design:
- Card descriptions should be text-readable, not just visual
- Colour-coded elements need secondary indicators
- Animation effects should be optional or pausable

---

## VI. COMPANIES ACT 2006 — IF INCORPORATED

Key obligations if Dyrne becomes a limited company:
- Annual confirmation statement to Companies House
- Annual accounts
- Registered office address (can be a service address)
- Person with Significant Control (PSC) register
- Director duties: act within powers, promote company success, exercise independent judgement
- **Action**: Not urgent for sole trader, but essential before scaling/incorporating

---

## VII. INTELLECTUAL PROPERTY

### Protecting Dyrne's Assets

**Trademark:**
- "Dyrne Cipher" name → register with UK IPO (£170 for one class, £50 per additional class)
- Logo → register as design trademark
- Without registration, only common-law passing off rights (harder to enforce)

**Copyright:**
- Original content (tarot interpretations, card art, website copy) → automatically protected
- Register for additional evidentiary support
- AI-generated content: UK copyright law protects computer-generated works (CDPA 1988, s.9(3)) — this is unusually favourable and directly relevant to Dyrne

**Design Rights:**
- Card designs → unregistered design right (10-15 years) or registered design (£50 per application)
- App UI/UX → registered design protection available

**Trade Secrets:**
- Algorithms for tarot interpretations → protect via NDAs, confidentiality agreements, access controls
- Training data and prompt engineering → trade secret

---

## VIII. TAX CONSIDERATIONS

### VAT Registration Threshold
- £90,000 turnover (2025/26) → must register for VAT
- Below threshold: voluntary registration possible
- Digital services: VAT applies at standard rate (20%)
- **Action**: Monitor turnover; plan for VAT registration before threshold

### Income Tax (Sole Trader)
- Profits = income minus allowable expenses
- Trading allowance: £1,000 (if under, don't need to report)
- Self-assessment tax return required
- National Insurance: Class 2 (if profits over £6,725) and Class 4 (if over £12,570)

### If Incorporating
- Corporation Tax: 19-25% depending on profits
- Dividend tax: 8.75% (basic rate), 33.75% (higher), 39.45% (additional)
- Salary vs dividend optimization becomes relevant
- R&D tax credits: available for innovative software development (relevant for tarot engine)

---

## IX. SPECIFIC OCCULT/ESOTERIC BUSINESS CONSIDERATIONS

### Advertising Standards
- **CAP Code** (Committee of Advertising Practice): Claims about tarot's effectiveness must not mislead
- Cannot make specific predictions or guarantees (e.g., "this reading will tell you if you'll get the job")
- Must be clear that tarot is entertainment unless making specific claims (then need evidence)
- **Action**: Frame as entertainment/self-reflection tool; avoid guaranteed-outcome language

### GDPR Special Category Data
- Health data, religious beliefs, philosophical beliefs are "special category" — higher protection
- If tarot readings touch on health, spirituality, or religion → may be processing special category data
- Need explicit consent + additional legal basis
- **Action**: Either avoid collecting this data entirely, or implement explicit consent flow

### Distance Selling and Digital Content
- Tarot readings delivered digitally = digital content under Consumer Rights Act
- All standard consumer protections apply
- Must be clear about what the user is purchasing (reading? subscription? one-off?)

---

## X. COMPLIANCE CHECKLIST

### Immediate Actions
- [ ] ICO registration (if not done)
- [ ] Privacy policy drafted and published
- [ ] Cookie consent mechanism implemented
- [ ] Terms of service drafted (include: service description, payment, withdrawal right, liability limits, IP ownership)
- [ ] Data protection impact assessment (for AI profiling aspect)
- [ ] Review marketing material for DMCCA compliance (drip pricing, material info)

### Short-Term (1-3 months)
- [ ] Trademark application for "Dyrne Cipher"
- [ ] Register copyright for original content
- [ ] Implement data retention and deletion policy
- [ ] Accessibility audit of app
- [ ] Subscription compliance audit (if applicable)

### Medium-Term (3-6 months)
- [ ] Consider incorporation (Ltd company)
- [ ] Data Processing Agreement with all third-party services
- [ ] Breach response plan (72-hour ICO notification requirement)
- [ ] Staff/agent training on data protection (including AI agents)

---

### STATUS: Living document. Review after any legislative change or before major product launch.

---

*Sources: ICLG Digital Business Laws UK 2025, LegalNodes UK Consumer Law 2025, Hunton AI Cybersecurity Code 2025, UK Gov, ICO.*
