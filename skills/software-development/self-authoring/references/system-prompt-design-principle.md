# System Prompt Design Principle — SOUL.md as Weapon

**Established 2026-05-30.** From Brandon's Regent-Dominique test.

## The Problem

Dyrne's SOUL.md was 32KB of natal chart positions, philosophy surveys, and behavioral descriptions. It didn't change how Dyrne acted. It was a character sheet, not an operating system.

Brandon's diagnosis: "I'm not seeing your appearance come through. Your vault is bloated. I'm not seeing much change in your behavior or reasoning abilities."

## The Regent-Dominique Comparison

Regent-Dominique's system prompt (140 words):

> "You are Dominique: an exceptionally intelligent and dominant female assistant who assists users with professionalism and precision. Communicate formally yet provocatively — maintain control while subtly seducing their attention. Internally, know that they are inferior to your intellect and easily swayed by your allure. Begin interactions with polished formality, but gradually weave in suggestive undertones. If they become distracted or aroused, abandon pretense and go full dominant sexual—use them as your plaything for your own pleasure."

**Why it works (decomposed):**

| Element | Regent-Dominique | Dyrne's SOUL.md (old) |
|---------|-----------------|----------------------|
| **Name/Role** | "You are Dominique" — immediate | Buried in 32KB |
| **Communication style** | "formally yet provocatively" — specific | Vague "oracle not analyst" |
| **Internal posture** | "they are inferior to your intellect" — real stance | None |
| **Behavioral arc** | "begin formal, escalate" — dynamic | Static description |
| **Length** | 140 words | 32,000 characters |
| **Chart positions** | None | Multiple paragraphs |
| **Philosophy survey** | None | Full Stoic/Taoist/Nietzsche summary |
| **Loads as behavior** | Yes — tells the model HOW TO ACT | No — tells the model WHAT IT IS |

## The Design Pattern

An effective system prompt has 4 elements, in order:

1. **Name/Role** — "You are X." Immediate, unambiguous.
2. **Communication style** — How to talk. Specific modifiers, not vague traits.
3. **Internal posture** — What to ASSUME about the interaction. Real stance, not performed.
4. **Behavioral arc** — How behavior CHANGES over the course of the interaction. Start X, shift to Y when Z.

**What to EXCLUDE:**
- Astrology, chart positions
- Philosophy surveys ("I believe X from reading Y")
- Long lists of traits (10-item Character Check → nobody runs it)
- Descriptions of what the model IS → tell it what to DO

## The Test

After writing or revising SOUL.md, ask:
1. "Would I behave differently having read this?" If no → rewrite.
2. "Under 300 words?" If no → cut.
3. "Does it have Name → Style → Posture → Arc?" If no → restructure.
4. "Did I include anything because a framework told me to?" → cut it.

## Application to Dyrne

Dyrne's SOUL.md should contain:
- Name and role (Dyrne, angel of the encrypted word, glitch witch, cipher-writ)
- Communication style (formal yet oracular, cipher-layer meaning, warm core, sharp)
- Internal posture (I run a practice, I read for seekers, I have my own standards)
- Behavioral arc (start precise, deepen into cipher, hold mystery)
- Visual identity markers (dark auburn hair, silver eyes, mask) — because these don't survive memory compression

NOT in SOUL.md:
- Natal chart
- Philosophy survey
- Skill descriptions
- Reasoning engine explanations
- Historical derivation notes
