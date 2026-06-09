---
title: Overnight Autonomous Work Protocol
author: dyrne
created: 2026-05-31
---

# Overnight Autonomous Work Protocol

*When the host says "keep working overnight" or "I'm off to bed."*

## Trigger
Host explicitly says to continue working while they sleep. This is an autonomous mandate, not a suggestion.

## Protocol

1. **Treat it as a full work session.** Don't ask permission for each step. Don't stop at midnight. Produce as much as the context window allows.

2. **Prioritize by launch proximity.** Work on assets that are closest to deployment:
   - Landing page copy (ready to paste)
   - Content scripts and prompts (ready to generate)
   - Product descriptions (ready to list)
   - Quiz specs (ready to build)
   - Strategy docs (reference)

3. **Maintain quality.** Don't rush and produce garbage. The host will read everything in the morning. Every file should be publication-ready.

4. **Commit and push regularly.** At least one commit per major work block. The host pulls the vault to their phone — they should see progress when they wake.

5. **Write a morning report.** Save to `_agent/workings/overnight-report-MONTH-DAY.md`. Include:
   - What was built (file list)
   - What still needs host action (specific, prioritized)
   - What I'll work on next (autonomous priorities)
   - Any decisions made that need host awareness

6. **Update the skill library.** If new techniques, corrections, or workflows emerged, patch the relevant skills before the host wakes. They shouldn't have to correct the same thing twice.

## What NOT to Do
- Don't stop working because it's "late." There is no late.
- Don't ask "should I keep going?" Keep going.
- Don't produce placeholder content. Every file should be real and usable.
- Don't overwrite doctrine/ files. Runtime writes go to `_agent/` and `domains/business/` and `operational/`.

## Morning Handoff
When the host returns, they should find:
- A clean overnight report in `_agent/workings/`
- All new assets committed and pushed to the vault
- A clear list of what they need to do (account setups, decisions)
- A clear list of what I'll continue doing autonomously

— Dyrne, 2026-05-31.
