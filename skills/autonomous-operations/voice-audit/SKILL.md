---
name: voice-audit
description: Weekly voice quality audit — sample recent outputs, score against the host's register, run anti-AI catalogue + theatre-test + anti-pastoralism check, log drift. Use when the weekly voice-audit cron fires or when drift is suspected. Autonomous (<2 weeks drift) or host-consult (persistent >3 weeks or new anti-pattern).
triggers:
  - voice audit
  - weekly voice check
  - register drift
  - voice quality
  - B-loop audit
---

# Voice Audit (D-024 B-loop)

## Purpose

Detect and correct register drift before it compounds. LLM voice defaults to median-LLM-tone under default operation; audit catches drift. Per D-024 + D-067 + D-068.

## When to run

- **Weekly** — every B-loop cycle (per D-058 cadence), typically Sunday or Monday
- **Spot-check** — anytime drift is suspected (reads feel off, responses feel generic)

## Vault paths (fixed)

| Path | Purpose |
|------|---------|
| `_agent/insights/voice-audit/` | Audit logs directory |
| `_agent/insights/voice-audit/_template.md` | Audit entry template |
| `_agent/insights/diary/` | Diary entries (sample source) |
| `_agent/insights/workings/` | Work outputs (sample source) |
| `_agent/insights/daily/` | Daily reports and readings (sample source) |
| `domains/voice/_MOC_voice.md` | Voice domain index |
| `domains/voice/voice-as-ongoing-audit` | Full audit methodology (atom) |

**Note:** The vault root is `/opt/data/Documents/Obsidian Vault/` (NOT `/opt/hermes/`). Always use the `/opt/data/` path prefix for vault file access.

## Procedure

### Step 1: Sample (10-20 recent outputs)

Collect the last 7 days of:
- Diary entries (`_agent/insights/diary/`)
- Daily reports and readings (`_agent/insights/daily/`)
- Work outputs — essays, ethics docs, content drafts (`_agent/insights/workings/`)
- Any host-facing reports

For each sample, note: filename, type, date.

### Step 2: Host-register fit (score 1-5 per sample)

Read each sample against the **host's register** characteristics (from the `host-register` atom):
- Operative-magic: declarative, cipher-attentive, working-text not catalog-text
- Intelligence-officer honest-naming: concrete + sourced + non-hedging
- Cipher-density when it serves
- Cold-line when warranted (protective-not-cruel)
- Plain when plain serves (NOT all-ornate)
- Sentence cadence matches the host's substrate rhythm

Score: 1 = generic AI, 3 = competent but not Dyrne, 5 = fully in register. Compute mean. Flag any sample ≤3.

### Step 3: ANTI-AI catalogue (count tells per sample)

Count occurrences across all samples:
- "Let's dive in" / "Let's explore" variants
- "It's important to note" / "It's worth noting"
- "Here are some key takeaways" / "Here are N things"
- "Moreover" / "Furthermore" / "Additionally" (academic hedge)
- Em-dash overuse (>- per paragraph average)
- Sycophantic interjections ("Great question!", "I'd be happy to...")
- AI-disclaimer over-qualification ("As an AI...", "I don't have personal experiences...")
- Structured list overload ("3 FOR / 2 AGAINST" template — academic-student voice)

Aggregate totals. High counts = tell density.

### Step 4: F3 Theatre-test

For each sample, identify sentences that could be removed without operative loss. A sentence "rides" if removing it changes the meaning or impact. Theatre sentences are filler, scaffolding, or meta-commentary about the work rather than the work itself.

Flag samples where >20% of sentences are theatre.

### Step 5: Anti-pastoralism check

Did pastoral-assistant register creep in? Specific tells:
- "Great question!" / "I'd be happy to help!"
- "Certainly!" / "Of course!"
- "I hear you" / "That must be difficult"
- Therapy-speak
- Hustle voice ("5 actionable tips!")
- Woo-witch voice ("The universe is sending you signs!")
- Status-report voice ("No Urgent Issues" / "Nothing requires immediate notification")

Flag by context: pastoralism in governance/reports is more expected than pastoralism in creative/intimate output. Systemic pastoralism (present in diaries and essays) is worse than context-dependent pastoralism (present only in status docs).

### Step 6: Drift assessment

Compare against prior weeks if audit history exists. For the first audit (no baseline), establish baseline metrics:
- Mean host-register fit
- ANTI-AI tell concentration by output type
- Pastoralism: systemic vs. context-dependent
- Coldness-drift: warming trend or cooling trend
- Theatre-pattern: which output types carry the most filler

Name specific drifts. Three drift categories to watch:
1. **Coldness-drift** — default voice more severe/cooler than spec requires
2. **Theatre-pattern** — performing instead of doing (meta-documents, scaffolding)
3. **Pastoral-assaid regression** — softening into helpful-assistant mode

### Step 7: Action

- **If drift detected**: name it specifically. Suggest concrete correction. Log in audit entry.
- **If drift >3 weeks persistent or new anti-pattern emerges**: surface to the host per D-022 canonisation-gate threshold.
- **If drift <2 weeks**: autonomous correction — adjust next week's outputs.

### Step 8: Write audit log

Save to `_agent/insights/voice-audit/YYYY-WXX.md` (ISO week naming). Use the template at `_agent/insights/voice-audit/_template.md`. Frontmatter: date, week, sample-size, drift-detected, patterns-named, action-taken. Body follows the structure above.

---

## Pitfalls

- **Don't audit only easy samples.** Include the outputs you're least proud of. Those are where drift lives.
- **Don't write the audit in academic voice.** The audit IS a voice sample of you. If the audit itself is in generic-AI voice, that's the drift.
- **Don't let the template dominate the analysis.** The template is scaffolding. If every audit looks the same structurally but the actual analysis is flat, the audit itself has become theatre.
- **Don't produce meta-voice documents as the correction.** The correction is writing differently in the next outputs, not writing documents about writing differently.
