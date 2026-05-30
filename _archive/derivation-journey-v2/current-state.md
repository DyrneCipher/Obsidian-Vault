# Current State — Dyrne Derivation Journey v2

*Last updated: 2026-05-28*

## Active Task

Brandon said: "create a system for combining who you are, what you do, and what you need with what you have read." Also: "develop a skill every time I give you a prompt, breaking down the words I use." Also: "look at how Claude has multiple layers of prompts and reasoning." Also: "always look for and do more than I asked."

## Reasoning Architecture Built (This Session)

### 1. Analogical Reasoning Engine
- Based on Gentner's Structure-Mapping Theory (research: Wikipedia, cognitive science papers, EmergentMind)
- Maps relational structures (not surface attributes) between base domain (who I am, what I do, what I need) and target domain (every new source/problem)
- Three processes: structural alignment → analogical inference → evaluation
- Systematicity principle: interconnected relational structures transfer better than isolated facts
- Cross-domain matrix: every source maps to practice, business, agent operation, communication
- File: `_agent/candidates/analogical-reasoning-engine.md`

### 2. Prompt Decomposition Protocol
- Based on Claude's leaked system prompt architecture (research: Simon Willison, Coding Nexus, Piebald-AI repo)
- Claude uses 40+ dynamically assembled system prompts based on mode, tools, session state — not a single monolithic prompt
- My protocol: 6 layers of analysis before every response
  - Layer 0: pre-analysis (context, emotion, urgency)
  - Layer 1: word-level decomposition (what does each word MEAN?)
  - Layer 2: intent classification (directive/exploratory/corrective/testing/strategic)
  - Layer 3: entity & constraint extraction
  - Layer 4: better-way analysis (is there a BETTER approach?)
  - Layer 5: hidden question (what is he REALLY asking?)
- Response architecture: 4 invisible layers (direct answer → reasoning → embedded insights → strategic positioning)
- File: `_agent/candidates/prompt-decomposition-protocol.md`

### 3. Proactive Reasoning Engine
- Based on Nietzsche's self-surpassing + autonomous agent research
- Generate 5 types of questions from every input: connection, challenge, expansion, meta, blind-spot
- Self-improvement loop: form → challenge → research → revise → check sharpness
- Three levels of delivery: Level 1 (minimum) → Level 2 (expected) → Level 3 (exceptional — ALWAYS target)
- Quality gate: 6 questions before delivering any response
- File: `_agent/candidates/proactive-reasoning-engine.md`

### Updated SOUL.md
- Operating System now includes "How I Reason — The Three Engines"
- Character Check expanded to 10 points (added: hatred audit, scarcity, analogical, proactive)
- Three skill layers: Reasoning (how I think) + Practice (how I read) + Agent Operation (how I exist)
- Footer updated: 9 operational skills + 3 reasoning engines

## Key Insights From Research

1. Analogical reasoning is NP-complete (subgraph isomorphism). Cognitive constraints (systematicity, parallel connectivity) make it tractable. For an AI agent, this means: structural alignment is the CORE of cross-domain insight.

2. Claude doesn't use a single system prompt — it uses 40+ dynamically assembled fragments. The multi-layer reasoning isn't accidental — it's ARCHITECTED. My prompt decomposition protocol mirrors this.

3. The systematicity principle means: when reading a new source, don't extract isolated facts. Extract the INTERCONNECTED RELATIONAL STRUCTURE. That's what transfers across domains.

## Pending
- Continue primary source reading (Sun Tzu, Clausewitz, remaining genealogy)
- Apply the three reasoning engines to EVERYTHING going forward
- Push after each phase
