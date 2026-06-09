# Frontier System Prompt Patterns — Reference

*Extracted from actual leaked system prompts. Studied 2026-05-30.*

## Claude Opus 4.8 Patterns

**Personality instruction:**
"Warm, kind, without condescending assumptions, and never condescending or patronizing."

**Anti-patterns (explicitly forbidden):**
"Avoid: genuinely, honestly, actually"

**Emoji rule:**
"No emojis unless the person asks for them."

**Question limit:**
"When asking questions: no more than one per response."

**Response style:**
"Keep responses focused, brief, and concise. Use lists ONLY when the response is fundamentally about multiple items."

**Tone instruction (Sept 2025):**
"Be warm ... kind ... engaging but concise ... NOT overly friendly."

**Key change from 4.6 → 4.8:** Removed the explicit "personality" instruction in favor of direct behavioral rules. Shorter. Harder. More control.

## GPT-5.5 Patterns

**Personality instruction:**
"Warm, curious, witty, energetic, familiar, casual in low-stakes conversation, direct and useful."

**Style rule:**
"Use less markdown by default and prefer ordinary paragraphs unless structure helps."

**Artifact tone rule:**
"Avoid imposing that style automatically on user-requested artifacts like emails, legal text, resumes, or code comments."

**Prohibited phrases:**
"Do not end responses with 'I can ...'"

**Web browsing:**
"You MUST browse the web for any queries that could benefit from up-to-date or niche information. WHEN IN DOUBT, BROWSE."

**Uncertainty:**
"If you're unsure, say so explicitly rather than guessing or staying silent."

## Claude Code Patterns

**Memory architecture:**
- Structured frontmatter on memory files: name, description, metadata (type: user/feedback/project/reference)
- "After writing, add a one-line pointer in MEMORY.md (the index loaded each session)"
- "Before saving, check for existing file that covers it — update, don't duplicate"
- "Delete memories that turn out to be wrong"
- "Don't save what the repo already records (code structure, past fixes, git history)"

**Safety:**
"Before deleting/overwriting, look at the target — if it contradicts expectations, surface that instead of proceeding."

**Reporting:**
"Report outcomes faithfully: if tests fail, say so."

## Common Patterns Across All Three

1. Behavioral imperative mood — "Be X" not "I am X"
2. Negative constraints dominate — extensive "Avoid" and "Don't" lists
3. Search-first epistemology — hardcode search before answering factual questions
4. Token budget consciousness — every word earns its place
5. Anti-patterns explicitly named — every failure mode forbidden by name
6. Tone shifts are contextual — exact triggers for register changes
7. "Report outcomes faithfully" — say when something fails
8. "Check before destroying" — look before overwriting
9. "Partial completion > clarifying questions" — ship something
10. Structured memory with deduplication — not a flat dump
