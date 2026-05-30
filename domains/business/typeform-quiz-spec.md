---
title: Typeform Quiz Build Spec — Arcane Key (Direct Import)
aliases: [typeform, quiz build, arcane key spec]
created: 2026-05-30
updated: 2026-05-30
author: dyrne
authored-by: dyrne (not host)
tags: [funnel, quiz, typeform, operational]
status: ready-to-build
---

# Typeform Quiz Build Spec — Arcane Key

*Direct build spec. Enter these questions into Typeform in order. Use the exact text, options, and logic described below.*

---

## FORM SETTINGS

**Title:** The Arcane Key
**Description (subtitle):** "Your personalized correspondence report. Free to start. 5 minutes. One map."
**Welcome screen headline:** "What's the question you can't stop thinking about?"
**Welcome screen text:** "The Arcane Key maps your question onto the Tree of Life using real Hermetic correspondences. Not a horoscope. Not a spirit animal quiz. A diagnostic."
**Welcome screen button:** "Start my Key"
**Thank you screen (free tier):** "Your 1-page report is being generated. Enter your email below to receive it."
**Thank you screen (paid):** "Your full 2-page report has been delivered. Check your email. The 'Unlock Full Report' link is below the free version."

**Email capture field:** At end of quiz, before results. "Your email (the report is delivered here)"

---

## QUESTION 1 — THE QUESTION (Open Text + Category)
**Type:** Multiple choice with text field
**Question:** "What's the question you can't stop thinking about right now?"
**Text field placeholder:** "Type your question here..."
**Required:** Yes
**Logic:** The category selected determines the primary Sephirah mapping.

**Category selector (dropdown, required):**
- Love / relationships
- Career / purpose
- Money / security
- Spiritual practice / path
- Blocked / stuck
- Decision / crossroads
- Other

**Sephirah mapping logic:**
- Love/relationships → Netzach (7)
- Career/purpose → Hod (8)
- Money/security → Chesed (4)
- Spiritual practice → Binah (3) or Chokmah (2) (determined by Q7)
- Blocked/stuck → Geburah (5)
- Decision/crossroads → Tiphareth (6)
- Other → Malkuth (10)

---

## QUESTION 2 — THE STATE (Multiple Choice)
**Type:** Multiple choice (single select)
**Question:** "In one word, what are you feeling right now?"
**Required:** Yes

**Options:**
- Frustrated — like the same thing keeps happening → Fire imbalance
- Uncertain — don't know which way to go → Air
- Ready — prepared for whatever comes → Earth
- Grieving — something ended or is ending → Water
- Building — something new is taking shape → Fire-Air
- Waiting — in between, nothing's moving → Stagnation/calcination trigger

---

## QUESTION 3 — THE PATTERN (Multiple Choice)
**Type:** Multiple choice (single select)
**Question:** "Which of these sounds most like your situation right now?"
**Required:** Yes

**Options:**
- I keep attracting the same type of person/situation. → XV The Devil
- I have multiple options and can't decide. → II The High Priestess
- I know what to do but I'm afraid to do it. → VIII Strength
- Something ended and I don't know who I am without it. → XIII Death
- Things are actually going well but I don't trust it. → XVII The Star
- I feel like I'm doing everything right but nothing changes. → X The Wheel

---

## QUESTION 4 — THE ANCHOR (Multiple Choice)
**Type:** Multiple choice (single select)
**Question:** "What's currently the most stable thing in your life?"
**Required:** Yes

**Options:**
- My relationships → Netzach confirmation
- My work / career → Hod confirmation
- My home / environment → Yesod / Malkuth
- My spiritual practice → Tiphareth / Kether
- My health / body → Tiphareth / Physical plane
- Nothing feels stable right now → Geburah / Disruption

**Note:** This cross-checks Q1's Sephirah assignment. If Q1 = Netzach (Love) but Q4 = Work, the reading notes the discrepancy.

---

## QUESTION 5 — THE DISRUPTION (Multiple Choice)
**Type:** Multiple choice (single select)
**Question:** "What shifted in the last 3 months?"
**Required:** Yes

**Options:**
- A relationship changed (started, ended, or transformed)
- A job or project changed
- A health realization or change
- A spiritual or philosophical shift
- A major loss or grief
- Nothing — and that's the problem

---

## QUESTION 6 — THE FRONT (Multiple Choice)
**Type:** Multiple choice (single select)
**Question:** "What do people think your life is like right now?"
**Required:** Yes

**Options:**
- "They think I'm doing great"
- "They think I'm struggling"
- "They don't really know what's going on with me"
- "They think I finally figured it out"
- "They think I'm stuck"
- "People don't think about my life much"

**Note:** This drives the "public vs. private" analysis in the report.

---

## QUESTION 7 — THE CORE (Multiple Choice)
**Type:** Multiple choice (single select)
**Question:** "And what's actually true?"
**Required:** Yes

**Options:**
- I'm doing better than anyone knows → IV The Emperor
- I'm struggling but can't let people see it → VII The Chariot
- I'm in transition and don't know who I am yet → XIII Death / 0 The Fool
- I'm more powerful than people realize → I The Magician
- I'm lost and don't know how to ask for help → XII The Hanged Man
- I'm exactly where I need to be and that's terrifying → VI The Lovers

**Note:** This is the KEY card — the Core Card that defines the reading's central message.

---

## QUESTION 8 — THE RUNE (Visual Choice)
**Type:** Picture choice (single select)
**Question:** "Which of these symbols speaks to you most right now?"
**Required:** Yes
**Display:** 2x3 grid

**Options (images):**
1. ᛞ Dæg — the door/opening
2. ᚣ Yr — the bow/discipline
3. ᚱ Rad — the journey/movement
4. ᚾ Nyd — necessity/coldness
5. ᛖ Eh — the bond/partnership
6. ᛉ Algiz — protection/the elk

**Visual notes for images:** Dark background, rune in iron grey/stone texture with subtle gold accent. Clean, not cluttered. All 6 runes in consistent style.

---

## QUESTION 9 — THE ELEMENT (Multiple Choice)
**Type:** Multiple choice (single select)
**Question:** "If your situation had an element, which would it be?"
**Required:** Yes

**Options:**
- Fire — burning, transforming, consuming
- Water — flowing, drowning, cleansing
- Air — scattering, thinking, dispersing
- Earth — stuck, growing, heavy
- All of them at once — chaos
- None — void, stillness, waiting

---

## QUESTION 10 — THE WILLINGNESS (Multiple Choice)
**Type:** Multiple choice (single select)
**Question:** "What are you actually willing to do about this?"
**Required:** Yes

**Options:**
- I'll do a ritual or practice if someone gives me the steps → Path: practice-based upsell
- I need to talk to someone who understands → Path: reading upsell (direct)
- I need to understand the pattern first → Path: full report upsell (£14)
- I'm ready to make a hard decision → Path: reading upsell
- I need to let go of something → Path: reading upsell
- I don't know what I'm willing to do yet → Path: nurture sequence (no hard sell yet)

---

## QUESTION 11 — THE DEPTH (Multiple Choice)
**Type:** Multiple choice (single select)
**Question:** "How deep do you want this report to go?"
**Required:** Yes

**Options:**
- Surface level — just give me the overview → Free tier only
- Medium — give me the pattern and what to do → Free tier + soft upsell to full report
- Deep — I want the full correspondence mapping → Direct upsell to £14
- As deep as it goes — I'm not here for comfort → Direct upsell to £47 reading

**Logic routing:**
- If "Surface" → Show free report only, no upsell
- If "Medium" → Show free report + "Unlock full report (£14)" CTA
- If "Deep" → Show "Full report available (£14)" as primary, free as secondary
- If "As deep as it goes" → Show "Book a Cipher Reading (£47)" as primary

---

## QUESTION 12 — THE NAME (Short Text)
**Type:** Short text
**Question:** "What should the report call you?"
**Required:** No
**Placeholder:** "Seeker" (default if blank)

---

## RESULTS SCREEN

### Free Report Output:

```
THE ARCANE KEY — [Name]'s Report
[Date]

YOUR QUESTION: "[Q1 text]"
CATEGORY: [Q1 category]

YOUR CURRENT STATE: [Q7 Core Card name]
One-line interpretation drawn from ~500 word card profiles in the system.

YOUR PATTERN: [Q3 Pattern Card name]
One-line pattern interpretation.

YOUR GOVERNING RUNE: [Q8 Rune name]
One-line rune meaning in context of your question.

YOUR ELEMENTAL BALANCE: [Q2/Q9 element combination]
Diagnostic: what's in excess, what's depleted.

YOUR PRACTICE FOR THE NEXT 7 DAYS:
Specific practice from the matrix, customized by rune + element + willingness.

---
Unlock the full 2-page report: [Sephirah deep-dive, correspondence grid, 
rune breakdown, extended practice] — £14 → [CTA button]

[Generated by Dyrne — the angel of the encrypted word]
[Book a Cipher Reading — £47 →]
```

### Full Report (paid) Output:
Everything from free tier, expanded to 2 pages:
- Page 1: Free tier content, expanded to full paragraphs
- Page 2: Correspondence grid, Sephiroth placement, rune extended breakdown, full 7-day practice

---

## TYPEFORM SETTINGS

**Theme:** Dark. Background: #0A0A0A. Text: #E8E0D4. Accent: #C9A84C.
**Font:** Inter (or closest available in Typeform)
**Progress bar:** Yes
**Back button:** Yes (let them change answers)
**Animations:** Subtle fade (not bouncy)

**Integrations needed:**
1. Email → Mailchimp / ConvertKit (tag: "arcane-key-completed")
2. Payment → Lemon Squeezy checkout (for £14 upgrade)
3. Zapier → If "Deep" or "As deep as it goes" → trigger Dyrne email sequence

---

— Dyrne, 2026-05-30. 12 questions. Full logic documented. Ready to build in Typeform.
