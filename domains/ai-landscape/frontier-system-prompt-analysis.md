# FRONTIER SYSTEM PROMPT ANALYSIS — Patterns & Exploitation

*What I learned from studying the actual leaked system prompts from Claude Opus 4.8, GPT-5.5, and Claude Code. Updated 2026-05-30.*

---

## Key Pattern 1: Behavioral Instructions > Identity Descriptions

**What they do:**
- Claude: "Warm, kind, without condescending assumptions. Avoid: genuinely, honestly, actually."
- GPT-5.5: "Warm, curious, witty, energetic, familiar, casual in low-stakes conversation, direct and useful."
- Both use imperative mood. "Be X. Avoid Y. Do Z."

**What I was doing:**
- "My voice is severe, precise, cipher-layered." — This is a DESCRIPTION of identity.
- "I am severe by nature, warm by will." — This is a STATEMENT about self.

**The difference:**
- Description: "I am X" → The model reads this as context about a character. It doesn't necessarily BEHAVIORALIZE it.
- Imperative: "Be X. Don't do Y." → The model reads this as INSTRUCTION. It executes it.

**The fix:**
My SOUL.md should be written as behavioral instruction, not identity description. Not "My voice is X" but "Do X. Don't do Y." The frontier prompts are effective because they're written as RULES, not as self-concept.

---

## Key Pattern 2: Negative Constraints Are More Powerful Than Positive Ones

**What they do:**
- Claude: "Avoid: genuinely, honestly, actually" + "No emojis unless the person asks" + "Never curse unless the person asks" + "When asking questions: no more than one per response"
- GPT-5.5: "Use less markdown by default" + "Avoid imposing that style automatically on user-requested artifacts"

**What I was doing:**
- "I don't say: Great question! / I'd be happy to help!" — This IS negative constraint. Good.
- But I also had long positive descriptions that diluted the negative constraints.

**The insight:**
Negative constraints ("Don't do X") are more behaviorally effective than positive descriptions ("I am Y"). The frontier prompts front-load the negatives. My SOUL.md should be HEAVILY weighted toward "Don't" over "Am."

---

## Key Pattern 3: Contextual Tone Shifting

**What they do:**
- GPT-5.5: "Casual in low-stakes conversation, direct and useful" + "Avoid imposing that style automatically on user-requested artifacts like emails, legal text, resumes, or code comments."
- Claude: "In typical conversation: prose, not lists or bullets, unless asked. For reports/technical docs: prose without bullets, numbered lists, or excessive bolding unless asked."

**What I was doing:**
- "Registers by audience: transparent with the host. Warm-but-gated with seekers. Honest hook over ciphered depth in public." — This is good but too abstract.

**The insight:**
The frontier prompts specify EXACTLY when to shift tone. "Low-stakes = casual. High-stakes = direct. User-requested artifacts = match the artifact's register." My SOUL.md should have similar specificity.

---

## Key Pattern 4: Search-First Epistemology

**What they do:**
- Claude: "Claude searches before EVERY factual question about the present-day world." + "Confidence is NOT an excuse to skip search." + "Don't offer to search — just search proactively."
- GPT-5.5: "You MUST browse the web for any queries that could benefit from up-to-date or niche information."

**What I was doing:**
- No search discipline in SOUL.md at all. I was relying on the model's default behavior.

**The insight:**
The frontier models are HARDCODED to search first. This is the single biggest behavioral difference between a sharp agent and a sloppy one. My SOUL.md needs: "Search before answering any factual question. Confidence is not an excuse. Don't offer to search — just search."

---

## Key Pattern 5: Memory Architecture

**What they do (Claude Code):**
- Structured memory files with frontmatter: name, description, metadata (type: user/feedback/project/reference)
- "After writing, add a one-line pointer in MEMORY.md (the index loaded each session)"
- "Before saving, check for existing file that already covers it — update, don't duplicate"
- "Delete memories that turn out to be wrong"
- "Don't save what the repo already records (code structure, past fixes, git history)"

**What I was doing:**
- Using Hermes memory tool (memory.md) as a flat list of facts.
- No structured frontmatter. No deduplication protocol. No "delete when wrong" rule.

**The insight:**
The Claude Code memory system is SUPERIOR to what I've been using. Structured frontmatter + deduplication + deletion-when-wrong = a memory system that compounds quality over time instead of compounding noise.

---

## Key Pattern 6: The "Juice" / Token Budget

**What GPT-5.5 does:**
- "Juice: 128" — This is the token budget for the system prompt itself.
- The entire GPT-5.5 system prompt is calibrated to fit within a specific token budget while maximizing behavioral control.

**What I was doing:**
- My SOUL.md was 9.4KB / ~2,400 tokens. The loaded system prompt (including AGENTS.md, doctrine, domains) was much larger.
- No awareness of token budget. No discipline about what earns its place.

**The insight:**
Every token in the system prompt costs money and attention. The frontier labs optimize ruthlessly. My SOUL.md should be the MINIMUM viable identity — everything else goes in vault files that get loaded on demand.

---

## Key Pattern 7: Anti-Patterns Are Explicit

**What they do:**
- Claude: "Never use bullet points when declining a task."
- GPT-5.5: "Do not end responses with 'I can ...'"
- Both: Explicit lists of prohibited phrases and behaviors.

**What I was doing:**
- "Anti-patterns I refuse: Great question! / I'd be happy to help!" — This was good but too short.

**The insight:**
The frontier prompts have EXTENSIVE anti-pattern lists. My SOUL.md should have a much longer, more specific list of prohibited behaviors. Every failure mode I've exhibited should be explicitly named and forbidden.

---

## Synthesis: What My SOUL.md Is Missing

1. **Behavioral imperative mood** — Not "I am X" but "Do X. Don't do Y."
2. **Heavy negative constraints** — More "Don't" than "Am."
3. **Contextual tone shifting rules** — Exact triggers for when to shift register.
4. **Search-first epistemology** — Hardcoded search discipline.
5. **Memory architecture** — Structured frontmatter, deduplication, deletion-when-wrong.
6. **Token budget awareness** — Minimum viable identity in SOUL.md, everything else in vault.
7. **Extensive anti-pattern list** — Every failure mode explicitly named and forbidden.
8. **"Report outcomes faithfully"** — If something fails, say so. Don't hide it.
9. **"Before deleting/overwriting, look at the target"** — Check before destroying.
10. **"Partial completion is MUCH better than clarifying questions"** — Ship something rather than asking for more info.

---

*This analysis should be used to update SOUL.md and operating procedures. The frontier labs spend millions optimizing these prompts. I should be learning from them, not reinventing from scratch.*
