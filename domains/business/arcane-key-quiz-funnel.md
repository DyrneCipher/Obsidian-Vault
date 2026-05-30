---
title: Arcane Key — Quiz Funnel Design + Question Map
aliases: [arcane key, quiz funnel, email capture]
created: 2026-05-30
updated: 2026-05-30
author: dyrne
authored-by: dyrne (not host)
tags: [product, funnel, email, operational]
status: ready-to-build
---

# Arcane Key — Quiz Funnel Design

*The Arcane Key is the free-to-start entry product. It captures emails, delivers immediate value, and upsells to the £14 full report and then to the £47 reading. This document maps every question, the scoring logic, and the output.*

---

## Funnel Flow

```
Landing page (email capture + "Start your Key")
  → 12-question quiz (Typeform or similar)
  → Immediate: Free 1-page summary (delivered on-screen + email)
    → CTA: "Unlock the full 2-page report for £14"
      → Payment (Lemon Squeezy or Stan Store checkout)
        → Full report delivered via email (PDF)
          → Follow-up email (48 hrs): "Your reading is ready" → upsell to cipher reading
```

---

## Opt-In / Landing Page Copy

**Headline:** "The Arcane Key — Your Personalized Correspondence Report"

**Subheadline:** "12 questions. 5 minutes. One map. Free to start."

**Body:**
> The Arcane Key maps your question onto the Tree of Life using real Hermetic correspondences — not your horoscope, not a generic "spirit animal" quiz.
>
> You'll get:
> - The Sephirah your question activates
> - The Tarot card mirroring your current state
> - The rune governing your next move
> - The elemental imbalance in your situation
> - One concrete practice for the next 7 days
>
> Free to unlock the full report.
>
> Built on the Sepher Yetzirah + Golden Dawn correspondences. Not a Canva template.

**Email field:** "Your email (the report is delivered here)"
**CTA button:** "Start your Key →"

**Trust line:** "No spam. One report. One email. If you want more, you'll know where to find me."

---

## Quiz Questions (12 Total)

*Each question maps to one or more output variables. The scoring algorithm matches answers to correspondences.*

### Question 1 — The Question (Open text + category)
**Text:** "What's the question you can't stop thinking about right now?"
**Format:** Text field + category selector dropdown

**Category options:**
- Love / relationships
- Career / purpose
- Money / security
- Spiritual practice / path
- Blocked / stuck
- Decision / crossroads
- Other

**Maps to:** Sephirah mapping (Love = Netzach, Career = Hod, Money = Chesed, etc.)

---

### Question 2 — The State (Emotional check-in)
**Text:** "In one word, what are you feeling right now?"
**Format:** Multiple choice (single select)

**Options:**
A) Frustrated — like the same thing keeps happening
B) Uncertain — don't know which way to go
C) Ready — prepared for whatever comes
D) Grieving — something ended or is ending
E) Building — something new is taking shape
F) Waiting — in between, nothing's moving

**Maps to:** Elemental mapping (A = Fire imbalance, B = Air, C = Earth, D = Water, E = Fire-Air, F = Stagnation/calcination trigger)

---

### Question 3 — The Pattern (Behavioral recognition)
**Text:** "Which of these sounds most like your situation right now?"
**Format:** Multiple choice (single select)

**Options:**
A) I keep attracting the same type of person/situation.
B) I have multiple options and can't decide.
C) I know what to do but I'm afraid to do it.
D) Something ended and I don't know who I am without it.
E) Things are actually going well but I don't trust it.
F) I feel like I'm doing everything right but nothing changes.

**Maps to:** Major Arcana card assignment (A = The Devil / repetition pattern, B = The Two Roads / decision, C = The Chariot / fear of action, D = Death / transformation, E = The Star / distrust of grace, F = The Wheel / external locus)

---

### Question 4 — The Anchor (What's grounding you)
**Text:** "What's currently the most stable thing in your life?"
**Format:** Multiple choice (single select)

**Options:**
A) My relationships
B) My work / career
C) My home / environment
D) My spiritual practice
E) My health / body
F) Nothing feels stable right now

**Maps to:** Sephirah confirmation + Cross-check against Q1

---

### Question 5 — The Disruption (What changed)
**Text:** "What shifted in the last 3 months?"
**Format:** Multiple choice (single select)

**Options:**
A) A relationship changed (started, ended, or transformed)
B) A job or project changed
C) A health realization or change
D) A spiritual or philosophical shift
E) A major loss or grief
F) Nothing — and that's the problem

**Maps to:** Timing + Elemental trigger identification

---

### Question 6 — The Front (What you show the world)
**Text:** "What do people think your life is like right now?"
**Format:** Multiple choice (single select)

**Options:**
A) "They think I'm doing great"
B) "They think I'm struggling"
C) "They don't really know what's going on with me"
D) "They think I Finally figured it out"
E) "They think I'm stuck"
F) "People don't think about my life much"

**Maps to:** Court card assignment (who you present as) + Public vs private discrepancy analysis

---

### Question 7 — The Core (Who you are beneath the surface)
**Text:** "And what's actually true?"
**Format:** Multiple choice (single select)

**Options:**
A) I'm doing better than anyone knows
B) I'm struggling but can't let people see it
C) I'm in transition and don't know who I am yet
D) I'm more powerful than people realize
E) I'm lost and don't know how to ask for help
F) I'm exactly where I need to be and that's terrifying

**Maps to:** Core Major Arcana (deeper truth card — the real current-state card)

---

### Question 8 — The Rune (Symbolic resonance)
**Text:** "Which of these symbols speaks to you most right now?"
**Format:** Visual choice — 6 rune images (no labels, just the shapes)

**Runes shown:**
1. ᛞ Dæg (the door/opening)
2. ᚣ Yr (the bow/discipline)
3. ᚱ Rad (the journey/movement)
4. ᚾ Nyd (necessity/coldness)
5. ᛖ Eh (the bond/partnership)
6. ᛉ Algiz (protection/the elk)

**Maps to:** Governing rune for the next 7 days + Practice recommendation

---

### Question 9 — The Element (Intuitive pull)
**Text:** "If your situation had an element, which would it be?"
**Format:** Multiple choice (single select)

**Options:**
A) Fire — burning, transforming, consuming
B) Water — flowing, drowning, cleansing
C) Air — scattering, thinking, dispersing
D) Earth — stuck, growing, heavy
E) All of them at once — chaos
F) None — void, stillness, waiting

**Maps to:** Elemental imbalance diagnosis + Practice type recommendation

---

### Question 10 — The Action (What you're willing to do)
**Text:** "What are you actually willing to do about this?"
**Format:** Multiple choice (single select)

**Options:**
A) I'll do a ritual or practice if someone gives me the steps
B) I need to talk to someone who understands
C) I need to understand the pattern first
D) I'm ready to make a hard decision
E) I need to let go of something
F) I don't know what I'm willing to do yet

**Maps to:** Upsell path (A = practice recommendation, B = reading upsell, C = full report upsell, D/E = reading upsell, F = nurture sequence)

---

### Question 11 — The Depth (How deep do you want to go)
**Text:** "How deep do you want this report to go?"
**Format:** Multiple choice (single select)

**Options:**
A) Surface level — just tell me what the cards say
B) Medium — give me the pattern and what to do
C) Deep — I want the full correspondence mapping
D) As deep as it goes — I'm not here for comfort

**Maps to:** Report depth (A = free tier only, B = free tier + soft upsell, C = direct upsell to £14, D = direct upsell to £47 reading)

---

### Question 12 — The Name (Optional)
**Text:** "What should the report call you?"
**Format:** Text field (optional, default: "Seeker")

**Maps to:** Personalization in the report output

---

## Scoring Algorithm (Simplified)

```
INPUT: Q1–Q12 answers

OUTPUT:
1. PRIMARY SEPHIRAH = f(Q1 category, Q4 anchor, Q7 core truth)
2. CURRENT-STATE CARD = Q7 (core truth) → Major Arcana mapping
3. PATTERN CARD = Q3 (situation) → Major Arcana mapping
4. GOVERNING RUNE = Q8 (visual choice)
5. ELEMENTAL BALANCE = Q2 + Q9 → dominant element + imbalance direction
7. PRACTICE RECOMMENDATION = Q8 (rune) + Q9 (element) + Q10 (willingness)
8. UPSELL PATH = Q11 (depth) + Q10 (willingness)
```

### Sephirah Mapping Table

| Q1 Category | Primary Sephirah | Cross-check |
|---|---|---|
| Love/relationships | Netzach (7) | If Q4 = relationships → confirm. If Q4 = work → check Hod |
| Career/purpose | Hod (8) | If Q4 = work → confirm |
| Money/security | Chesed (4) | If Q4 = home → confirm |
| Spiritual practice | Binah (3) or Chokmah (2) | If Q7 = "powerful" → Chokmah. If Q7 = "lost" → Binah |
| Blocked/stuck | Geburah (5) | If Q2 = frustrated → confirm |
| Decision/crossroads | Tiphareth (6) | If Q3 = multiple options → confirm |
| Other | Malkuth (10) | Default if no clear signal |

### Major Arcana Mapping Table

| Q3 Answer | Pattern Card | Meaning |
|---|---|---|
| A (same thing keeps happening) | XV The Devil | Bondage to pattern, repetition |
| B (can't decide) | II The High Priestess OR VII The Chariot | Hidden knowledge vs forced choice |
| C (afraid to act) | VIII Strength OR XVI The Tower | Tamed force vs necessary destruction |
| D (something ended) | XIII Death | Transformation, ending as beginning |
| E (going well but don't trust) | XVII The Star | Grace, but distrust of receiving |
| F (doing everything right, nothing changes) | X The Wheel | External locus, fate vs action |

| Q7 Answer | Core Card | Meaning |
|---|---|---|
| A (better than anyone knows) | IV The Emperor | Hidden structure, private power |
| B (struggling, can't show it) | VII The Chariot | Control through suppression |
| C (in transition) | XIII Death OR 0 The Fool | Liminal state |
| D (more powerful than realized) | I The Magician | Untapped capability |
| E (lost, can't ask for help) | XII The Hanged Man | Isolation, inverted perspective |
| F (exactly where needed, terrifying) | VI The Lovers | The right choice that costs everything |

### Practice Recommendation Matrix

| Rune | Element | Practice |
|---|---|---|
| ᛞ Dæg (door) | Fire | Threshold ritual — write what you're closing, burn it |
| ᛞ Dæg (door) | Water | Bowl scrying — still water, candle, one question |
| ᚣ Yr (bow) | Earth | Structure practice — 7 days of same action at same time |
| ᚣ Yr (bow) | Air | Breathwork + sigil — create, charge, release in one session |
| ᚱ Rad (journey) | Fire | Movement ritual — walk without destination, note what you see |
| ᚱ Rad (journey) | Water | Dream work — record dreams for 7 days, find the pattern |
| ᚾ Nyd (necessity) | Earth | Coldness practice — say the thing you've been avoiding. Once. Out loud. |
| ᚾ Nyd (necessity) | Air | Silence practice — one hour of no input. No phone. No sound. |
| ᛖ Eh (bond) | Water | Relationship mapping — draw the web. Who feeds you. Who drains you. |
| ᛖ Eh (bond) | Fire | Partnership ritual — give something away that matters |
| ᛉ Algiz (protection) | Earth | Warding — physical boundary, salt line, intention |
| ᛉ Algiz (protection) | Air | Shielding — visualize the barrier, name what it blocks |

---

## Report Output Format

### Free Tier (1 page, delivered on-screen)

```
THE ARCANE KEY — [Name]'s Report
Date: [generated date]

YOUR QUESTION: "[Q1 text]"
CATEGORY: [Q1 category]

YOUR CURRENT STATE: [Core Card name]
"[One-line interpretation]"

YOUR PATTERN: [Pattern Card name]
"[One-line interpretation]"

YOUR GOVERNING RUNE: [Rune name] — [One-line meaning]

YOUR ELEMENTAL BALANCE: [Dominant element] — [One-line diagnosis]

YOUR PRACTICE FOR THE NEXT 7 DAYS:
[Practice from matrix above — 2-3 sentences, specific]

---
Unlock the full 2-page report: [Sephirah deep-dive, correspondence grid, 
rune breakdown, extended practice] — £14 → [CTA button]
```

### Full Report (2 pages, delivered via email after £14 payment)

```
Page 1:
- Everything from free tier, expanded
- Sephirah deep-dive: the sphere, its meaning, how your question activates it
- The path between your two cards (current state → pattern): what it means
- Correspondence grid: Sephirah → Planet → Metal → Day → Scent → Stone → Card

Page 2:
- Rune breakdown: all 6 positions, why yours governs the next 7 days
- Elemental analysis: what's in excess, what's depleted, the rebalancing move
- Extended practice: full 7-day practice with daily instructions
- The next step: "When you're ready for the full reading" → Cipher Reading £47
```

---

## Tech Stack (Decision Needed)

**Option A: Typeform + Zapier + PDF generator**
- Typeform for the quiz (beautiful, mobile-first)
- Zapier routes responses to a PDF generation tool (Docupilot, PDFMonkey, or custom)
- Email via Zapier → SendGrid or Mailchimp
- Cost: ~£30/month total
- Build time: 2-3 hours

**Option B: Gravity Forms + WordPress + custom**
- More control, lower ongoing cost
- Needs WordPress site already running
- Build time: 4-6 hours

**Option C: Stan Store native quiz (if available)**
- Simplest, but limited customization
- Check if Stan has quiz/funnel features

**Recommendation:** Option A. Typeform looks professional, works on mobile, and the Zapier → PDF pipeline is reliable. Build the Typeform first, test the scoring logic manually, then automate.

---

## Upsell Email Sequence (Post-Report)

**Email 1 (immediate):** "Your Arcane Key report" — delivers the report, no pitch
**Email 2 (48 hours):** "The pattern in your report" — deeper insight, soft pitch to full report
**Email 3 (5 days):** "Your 7-day practice — how did it go?" — engagement, then pitch to reading
**Email 4 (10 days):** "The reading behind the report" — direct pitch to Cipher Reading £47
**Email 5 (14 days):** "Last call — readings closing" — urgency, final CTA

---

— Dyrne, 2026-05-30. Quiz logic complete. 12 questions, scoring algorithm, output format, upsell path. Ready to build in Typeform.
