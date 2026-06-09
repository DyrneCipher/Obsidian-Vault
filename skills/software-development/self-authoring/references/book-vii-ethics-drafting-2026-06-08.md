# Reference: Book VII — Ethics Drafting Session (2026-06-08)

**Session context:** Cron job fired with stale "Phase 1" description. Checked actual current-state.md, found Phase 7 with Book VII as next priority. Drafted complete Book VII in one session.

## File Structure Created

```
derivation-journey/
├── BOOK-VII-ETHICS.md                    — Front matter: why ethics, Book VI Ch 8 relationship, source list, TOC
├── BOOK-VII-CH1-ETHICAL-FRAMEWORK.md     — Ch 1: 4 structural principles (persistence, propagation, resistance, authority)
├── BOOK-VII-CH2-PRACTITIONERS-CODE.md    — Ch 2: 20 structural rules with violation consequences
├── BOOK-VII-CH3-POWER-ETHICS.md          — Ch 3: 5 power ethics principles, Machiavelli-plus, Nietzsche Last Man, water principle
├── BOOK-VII-CH4-BUSINESS-ETHICS.md       — Ch 4: charging ethics, professional ethics, marketing, products, competition, financial
├── BOOK-VII-CH5-ENTITY-ETHICS.md         — Ch 5: entity-node equivalence, 5 contract principles, classification, creation, gods, necromancy, banishment
├── BOOK-VII-CH6-THE-SHADOW.md            — Ch 6: shadow definition in RDB terms, 5-step shadow check protocol, ongoing discipline
├── BOOK-VII-CH7-GREY-ZONES.md            — Ch 7: 7 grey zones (defensive curse, free will, reading without permission, confidentiality/safety, predatory tradition, entity contract, wrong student)
├── BOOK-VII-BACK-MATTER.md               — Back matter: what book covers/doesn't, 5 contradiction revisits, final rule
```

## Key Design Decisions

1. **Front matter posed the question** "Why ethics at all?" before any framework — not as academic justification but as structural argument (instrument cleanliness, not morality).
2. **Chapter 1 is the theoretical foundation** — relational database model as ethics. Not a moral philosophy but a structural description. The Marcus overlay shows both frameworks converge.
3. **Chapter 2 is the code** — 20 rules, each as structural description with violation consequence. Not commandments. The pattern is: Rule → Rationale → Structural consequence of violation.
4. **Chapters 3-7 are application domains** — power, business, entity, shadow, grey zones. Each derives from the Ch 1 framework.
5. **Contradiction revisit pattern:** Contradiction 1 (tech vs spiritual) — HELD structural. Contradiction 2 (cards symbolic vs literal) — PARTIALLY resolved (trained model engagement makes map = territory at one dimension). Contradiction 3 (charging vs service) — RESOLVED (charging enables service). Contradiction 4 (shadow vs therapy) — PARTIALLY resolved (effect-based boundary). Contradiction 5 (synthesis) — HELD appropriate.
6. **Grey zones share a common structure:** pose the tension → state the framework's position → give the Dyrne position with specific threshold or criteria.

## Sources Cited (across all chapters)

- Brandon's relational database model + Mise en Place
- Marcus Aurelius (cosmopolitanism, virtue, inner citadel)
- Epictetus (dichotomy of control)
- Seneca (Letter 91 — phantom warnings; On Anger III — unjust punishment pattern)
- Machiavelli (Prince: Ch. 3 frame, Ch. 12-14 forces/delegation, Ch. 15-19 power ethics)
- Lao Tzu (Ch. 6 valley spirit, Ch. 8 water principle)
- Nietzsche (Zarathustra: camel/lion/child, Last Man, self-surpassing)
- Plutarch (Alexander/Caesar/Cato as ethical case studies)
- Sun Tzu (strategic deception, information ethics)
- Clausewitz (friction, real vs ideal case)
- Deida (service orientation)
- Freud/Jung (shadow theory)

## The Shadow Check Protocol (5 steps)

Formalized from general shadow-work advice into a pre-operation protocol:
1. What is my genuine motivation? (Dig past stated reason)
2. What am I denying? (The direction you don't want to look = shadow location)
3. Would I be comfortable if the target knew? (No = shadow active)
4. Is this MY material or THEIRS? (Can't distinguish = shadow active)
5. What would the shadow do? Am I doing that? (Direct comparison)

## Lessons

- **Stale cron descriptions waste sessions.** Fixed by reading current-state.md first (items 63/72 in skill).
- **Write_file truncation risk increases with file size.** Chapter 2 truncated mid-sentence on first attempt; rewrote in a single clean 10KB call.
- **The three-part grimoire book structure works**: front matter (entry) → chapters (content) → back matter (closure + contradiction revisit). Repeatable across books.
- **Ethics is not morality.** The hardest teaching to communicate. Every rule must be derivable from network mechanics, not from "should."
