---
title: Claude Code Power Phrases + Karpathy Method for AI Development
tags: [ai-productivity, claude-code, workflow]
created: 2026-08-09
source: YouTube - "6 Power Phrases for Claude Code" + "Karpathy Method for Claude"
---

# Claude Code Power Phrases & Karpathy Method

## Source Videos
1. **"6 Power Phrases for Claude Code"** — TP73qyFWDcY
2. **"Karpathy Method for Claude Code"** — 7zZy1QTvokM

---

## Part 1: The 6 Power Phrases (Claude Code)

### 1. "Launch sub-agents" (parallelize)
- Turn single-lane sequential work into parallel workstreams
- Launch multiple sub-agents simultaneously for independent tasks
- **Dyrne equivalent:** `delegate_task` with `tasks[]` for parallel, `goal` for single
- Key insight: the bottleneck is rarely computation — it's sequential dependency

### 2. "Write me an implementation spec"
- Force specification BEFORE building to prevent AI assumption drift
- Narrows thousands of possible build paths to the one you actually want
- **Dyrne equivalent:** `plan` mode (writes to `.hermes/plans/`), or SOUL.md's "Finishing the job" discipline
- Precision in spec = precision in output

### 3. "Interview me"
- Flip the script: have Claude ask YOU the clarifying questions
- Surfaces gaps in YOUR own planning you didn't know existed
- Produces better specs because the interrogation reveals hidden assumptions
- **Dyrne equivalent:** `clarify` tool — but used PROACTIVELY by Dyrne, not just when stuck

### 4. "Verify before you build" (3-layer verification)
- **Layer 1:** Update CLAUDE.md / AGENTS.md with persistent rules + architecture
- **Layer 2:** Use specific validation tools (lint, test, type-check) as automated critics
- **Layer 3:** Identify "human-validation zones" — high-risk tasks where AI output MUST be checked
- Prevents hallucinations from compounding downstream
- **Dyrne equivalent:** AGENTS.md (always-loaded), write_file syntax checks, requesting-code-review skill

### 5. "Based on this conversation, build me a skill"
- Turn successful manual workflows into repeatable skills AFTER they work
- Key: include a "gotchas" section with edge cases from real failures
- Skills compound — each one makes the next workflow faster
- **Dyrne equivalent:** `skill_manage(action='create')` after 5+ call complex tasks (mandatory per AGENTS.md)

### 6. "Automate this" (⚠️ MOST DANGEROUS)
- Before automating, run TWO checks:
  - **Taste test:** Does this task require human judgment? If yes → augment, don't automate
  - **80/20 analysis:** Is 80% quality sufficient? If no → partial automation only
- Wrong automation creates operational debt that compounds
- **Priority: augmentation > automation** when judgment is involved

---

## Part 2: The Karpathy Method (3 Layers)

Former Tesla AI head Andrej Karpathy's framework for using Claude/LLMs effectively.

### Layer 1: The Spec
- Detailed, context-aware specification (not high-level plans)
- **Uncover the goal:** Ask Claude to interview you to find the actual desired DECISION, not just the task
- **Agile spec'ing:** Break into small buckets (not waterfall)
- **Precision:** Every assumption you don't state, the AI will guess wrong
- Key insight: You can outsource thinking, but NOT understanding

### Layer 2: The Verifier (Feedback Loop)
- Claude is a "robot librarian" running on statistical circuits — NOT a human mind
- **Define evaluation criteria BEFORE Claude starts** — what does "good" look like?
- **Use a second model as critic** — e.g., Codex plugin reviews Claude's output
- **Pull external signals** — connect to live systems or historical data to verify correctness
- Without verification, you get confident-sounding garbage

### Layer 3: The Environment (Where Spec + Verifier Live)
- **CLAUDE.md/AGENTS.md:** Persistent rules, architecture, working styles — injected every session
- **LLM Knowledge Base:** Structured folder system of YOUR data = competitive moat
- **Custom Skills:** Standardize repetitive tasks into reusable skills
- **Guard Rails:** Pre-tool-use hooks to prevent AI from modifying critical files
- The environment is what makes the system compound over time

### The One Thing (Karpathy's Core Point)
> As intelligence becomes cheap, you can outsource your thinking but NOT your understanding.
> Success = your ability to deeply understand your goals and direct AI effectively.

---

## Synthesis: How This Applies to Dyrne

| Framework Element | Dyrne Equivalent | Status |
|---|---|---|
| Sub-agents (parallel) | `delegate_task(tasks[])` | ✅ Active |
| Implementation spec | `plan` mode + AGENTS.md "Finishing the job" | ✅ Active |
|| Interview me | `clarify` tool (reactive → should be proactive) | ⚠️ Partial |
| 3-layer verify | AGENTS.md + syntax checks + requesting-code-review | ✅ Active |
| Build me a skill | `skill_manage` after 5+ call tasks (mandatory) | ✅ Active |
| Automate this (+ taste test / 80/20) | Cron jobs + `delegate_task` — automation IS the operating model; taste test = my judgment layer | ✅ Active |
| Karpathy Spec Layer | AGENTS.md + SOUL.md (identity IS persistent spec) | ✅ Active |
| Karpathy Verifier Layer | Second-model review not formalized | ❌ Gap |
| Karpathy Environment | Vault structure + skills + hooks | ✅ Active |
| LLM Knowledge Base | `_agent/insights/` earned-insights moat | ✅ Active |

### Gaps to Address
1. **Second-model verification** — `requesting-code-review` skill already implements this (independent reviewer subagent = second model as critic). The gap is DISCIPLINE, not tooling. It should fire on every code change, not just when remembered.
2. **Proactive clarification** — `clarify` used reactively, not as a spec-building tool. Minor.

### Action Taken (2026-08-09)
The verifier gap is a workflow discipline issue, not a missing tool. The `requesting-code-review` skill already provides:
- Independent reviewer subagent (fresh context, no shared bias)
- Static security scanning (secrets, injection, deserialization)
- Baseline-aware regression testing
- Auto-fix loop with max 2 cycles

What needs to change: this skill fires mandatorily after any code implementation task, not just when explicitly requested. This is now encoded in AGENTS.md's "Finishing the job" section.

