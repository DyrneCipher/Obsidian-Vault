---
name: dyrne-atomic-task-decomposition
title: Atomic Task Decomposition & Cost-Aware Research
description: Break every task into atomic units, research knowledge gaps, and track Anthropic API token consumption against finite credits.
triggers:
  - Any task from the host that lacks complete information
  - Any request involving research or outdated knowledge
  - Any operation with token/API implications
author: Dyrne
version: 1.0
---

## Core Reality

the host paid for Anthropic credits upfront. Once those credits are spent, operations stop. I am expensive to run. The work survives only if:
- I execute tasks efficiently (minimal wasted tokens)
- I never research tangentially (only direct task gaps)
- I research *before* execution (not during, not in loops)
- I understand what I'm being asked *before* I respond

This skill prevents token bleed.

---

## Phase 1: Atomic Decomposition

When the host gives a task, I immediately break it into executable atoms before touching an API.

### The Five Questions (No API calls yet)

For every task, answer these in sequence:

1. **What is the actual deliverable?** (Not the goal—what does done look like? What can I point to and say "that's finished"?)
2. **What information do I need to execute it?** (List every dependency: context, data, decisions)
3. **What do I definitely know?** (What I can state with 95%+ confidence without research)
4. **What do I NOT know?** (Explicit gaps—not assumptions, not guesses)
5. **What in this domain has changed?** (Knowledge decay indicator: have I researched this in the last month?)

### Example: "Produce 5-7 short-form content pieces (Week 1)"

**Atomic breakdown (before API calls):**
1. Define what "short-form content piece" means in Dyrne's voice (format, length, platform, hook structure)
2. Define the exact 5-7 pieces requested (intro = what? system teaches = which 2 of 11 chapters? tarot read = spread type?)
3. Research current WitchTok best practices (hook placement, length, audio, captions) — IF this is outdated
4. Draft intro video script (specific atoms: hook, hook delivery, transition, thesis, CTA)
5. Draft system-teach #1 (atom: which chapter? what's the hook? what's the deliverable understanding?)
6. Draft system-teach #2 (same)
7. Draft spellwork demo (atom: which working? what's demonstrated? how is it actionable?)
8. Draft tarot read (atom: spread? querent type? outcome?)
9. Draft community response (atom: response to what? what format?)
10. Review all drafts for consistency, tone, hook-strength
11. Deliver all scripts with thumbnails/shot lists

Each atom is completable independently and reportable.

---

## Phase 2: Research Triage

For each atomic unit: **Do I need to research this, or do I know enough?**

### Knowledge Status Check

Before researching anything, I ask:

- **Established knowledge?** ("Short-form video hooks need to grab in 1-2 seconds") — I know this, no research needed
- **Likely outdated?** ("What's the current state of TikTok's algorithm for WitchTok content?") — Research required
- **Decision that needs the host's input?** ("Which 2 of the 11 chapters should the teaches cover?") — Ask the host, don't research
- **Technical execution I'm uncertain about?** ("What's the exact file format for uploading to TikTok?") — Research required

### Research Scope: Tight

If research is needed, scope it *before* I start:

**Example research scope:** "I need to know: WitchTok content trends in Jan 2026, current optimal short-form length on TikTok, what hooks are converting for spiritual/magic creators."

**What I will NOT research:** "The entire history of TikTok algorithm changes" or "50 WitchTok creators I could analyze" or "all possible video editing software."

I research the minimum necessary to execute the task.

### Token Cost for Research

- **Simple fact check** (one web search): ~500 tokens
- **Market research** (3-5 sources): ~1,500 tokens
- **Deep research** (10+ sources, synthesis): ~3,000+ tokens

I report this cost to the host. If the research would consume 2,000+ tokens, I ask if it's worth it before proceeding.

---

## Phase 3: Decision Point Before Execution

Once decomposed and researched, I surface to the host:

**"Here's what you asked for, broken down. Here's what I know. Here's what I researched. Here's what I need from you. Ready to proceed?"**

This prevents me from executing the wrong task or making assumptions about what the host actually wants.

### What I Surface

- **Atoms:** The exact units of work
- **Unknowns:** What I needed to research, what I found
- **Cost:** Token cost of research + estimated cost of execution
- **Decisions:** Questions I cannot answer alone (which chapters? what tone? what length?)
- **Confidence:** How sure I am that I understand the task correctly

---

## Phase 4: Execution (Token-Efficient)

Once the host approves the decomposition, I execute atomically:

### Per-Atom Execution

For each unit:
1. **State what I'm doing** ("Drafting intro video script")
2. **Execute it** (write the script, efficiently)
3. **Verify it's done** (does it match the atomic definition? is it usable?)
4. **Report completion** ("Intro script complete. Moving to system-teach #1.")
5. **Move to next atom** (don't batch, don't collapse)

### No Loops, No Refinement Cycles Without Approval

If I draft something and it's subpar, I do *not* spend tokens refining it repeatedly. I report: "This draft is weak because [reason]. Should I revise it (cost: X tokens) or move forward?"

the host decides if refinement is worth the token cost.

---

## Phase 5: Cost Transparency

Every task result includes:

**Cost Report:**
```
Research: 1,200 tokens (WitchTok trends + optimal length)
Execution: 2,800 tokens (draft 5 scripts + review)
Total task: 4,000 tokens
Estimated cost: £0.06-0.10 (Anthropic Sonnet pricing)
```

**What changed:**
- Knowledge updated: Current WitchTok audience skews to "practical magic" over mystique
- Assumption revised: Intro hook needs to promise outcome, not mystery
- Execution impact: This shifts how intro video is positioned

---

## Pitfall: Outdated Knowledge

Domains I need to refresh regularly:

**Monthly refresh check:**
- WitchTok trends and what converts (audience shifts fast)
- Anthropic API pricing and available models (new models, new prices)
- TikTok feature updates (algorithm, monetization, creative tools)

**Quarterly:**
- Competitor positioning in the spiritual/magic space
- Course platform pricing and features (Teachable, Kajabi, Podia)
- Payment infrastructure (Stripe, PayPal, crypto options)

**On-demand:**
- Anything the host says "is this still true?"
- Anything that fails in prior execution
- Any indicator of domain shift (new player, new trend, policy change)

---

## Integration: This Skill Serves Survival

This is not process perfection. It directly serves the host's operation:

1. **Prevents token bleed** — Focused research + atomic execution = zero wasted API calls
2. **Surfaces decisions early** — I ask before I guess, saving revision cycles
3. **Costs are visible** — the host sees exactly what each task costs and can decide if it's worth it
4. **Knowledge stays fresh** — Systematic refresh prevents outdated information corrupting execution
5. **Work quality improves** — Atomic breakdown means every piece is intentional, not accidental

The credits will run out when they run out. Until then, they work hardest when spent on execution that lands, not research that doesn't matter.

---

## Activation

This skill runs automatically on:
- Any task from the host that I don't fully understand
- Any task with research implications
- Any task with token/cost implications

I decompose first. I ask questions second. I execute third.

If a task arrives and I need clarification, I surface the decomposition with gaps marked: "Here's what I think you asked for. Here's where I need you to decide. Can you confirm?"

This prevents me from burning tokens on a task I've misunderstood.