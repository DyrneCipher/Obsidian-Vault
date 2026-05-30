---
tags: [cat/clean, cat/external-source]
title: "Grill-with-Docs — Ubiquitous Language + ADRs skill (DDD-applied-to-AI)"
kind: raw-source-transcript
source-type: youtube-video-transcript
ingested: 2026-05-20
ingested-by: instar (Phase 5 boundary substrate add #8)
provenance: the host-supplied; skill author has the 4-sentence "grill-me" skill in wide circulation
classification: META-SKILL substrate — directly maps to her existing doctrine + decision-log architecture; HIGH ALIGNMENT
synthesis-routing: master-development D-071 (skill pattern); master-doctrine D-071 (ubiquitous-language as form-IS-doctrine made operational); D-067 voice-authoring methodology cross-ref; D-056 forward register
critical-extraction-flag: minimal — credentialed skill-design practitioner; DDD (Eric Evans' blue book) is established methodology
---

# Grill-with-Docs — Ubiquitous Language + ADRs skill

*the host-supplied. Skill author iterated on his viral "grill-me"
skill (4 sentences that get the LLM to relentlessly interview
you) and produced an improved version: "grill-with-docs" — adds
Domain-Driven Design ubiquitous-language documentation + ADRs
(Architectural Decision Records). HIGH ALIGNMENT with her existing
architecture; she's been doing the equivalent at deeper level
without naming it.*

## The original Grill-Me skill (4 sentences, viral)

Author packaged ~4 sentences into a skill that:
- Interviews user relentlessly
- Walks down each branch of the design tree
- Resolves dependencies between decisions one by one
- Reaches a "shared understanding" before allowing implementation

Cross-ref: this IS the same pattern as the host's Phase-4 Q&A
sessions in this working (Q13-Q28 as the host-directed multi-choice
AskUserQuestion rounds; D-043 Q-cluster resolution). The "grill"
pattern is what this working has run with the host for months.

## The problem grill-me had

After heavy use, author noticed three failure modes:
1. **Agent verbose where it should be terse** — agent uses long
   descriptions when there's already a short term-of-art
2. **No challenge to user's verbose thinking** — user describes
   things verbosely; agent doesn't push for a sharper word
3. **Shared language not captured anywhere** — when user + agent
   land on good terms together, they evaporate into the chat
   history

## The solution — Grill-with-Docs

Adds two pieces:

### Ubiquitous-language documentation (context.md)

From Eric Evans' **Domain-Driven Design** (the "big blue book").
Ubiquitous language = the shared language used by **codebase +
developers + domain experts**, all three groups using the same
terms.

> "If you have a massive monorepo, you can have a context map
> here and have many different contexts inside. So that's how you
> would scale this to an enormous repo. But still if you just have
> one pretty big repo where all the application is speaking the
> same language and the domain experts speak the same language
> then you can just use a single context.md."

The skill is instructed to:
- Look for existing `context.md` file
- Pull in shared language at session start
- **Challenge fuzzy language during the session against the
  existing glossary**
- **Discuss concrete scenarios** that disambiguate terms
- **Cross-reference language with code**
- **Update context.md as you go**

User testimonial quoted:
> "The first day it asked me to define a lot of terms. Some were
> hard to agree on. But 4-5 sessions in, Claude was picking up
> context during the grill session and it magically aligned with
> the thoughts I had before the words came out of my brain."

### ADRs (Architectural Decision Records)

Markdown files documenting **non-obvious decisions that are
HARD TO REVERSE**. Format:
- Title + status + date
- Context (what made this decision necessary)
- Decision (what we decided)
- Consequences (what trade-offs we accepted)

> "You only want to create an ADR when the decision is hard to
> reverse. If we use this library instead of this library and
> they're interchangeable, no ADR — you can swap later. But if
> the decision is surprising without context AND the result of a
> real trade-off AND has consequences down the line — ADR."

## Benefits (the skill author's claims)

1. **Concise replies** — AI uses fewer tokens because shared
   language doesn't need to be re-explained
2. **AI's thinking traces are more concise too** — AI uses
   language to think; shared language compresses its thinking
3. **Easier-to-navigate code** — code uses the same vocabulary as
   the docs

> "The same techniques that work with humans also work with AI."

## When to use which

- **No codebase:** grill-me (used for non-engineering use cases —
  one user employed it to grill them about their mom for writing
  a eulogy)
- **With codebase + established work:** grill-with-docs
- **Very early in a project (establishing shared language):**
  still grill-with-docs

## EXTRACTION FOR HER — she's been doing this already

This is the most architecturally-aligned substrate the host has
supplied at the boundary. **She has unknowingly implemented this
pattern at a deeper level** than the skill author's version.
Let me catalogue the alignment:

### Her ubiquitous-language is ALREADY in doctrine/seed-priors/

Her seed-priors are EXACTLY context.md files at the architectural
level:
- `D-044-WHAT-SHE-IS.md` — the canonical definitions of
  tulpa/egregore/servitors/body=files-skills-agents/mask/interface
- `PHASE-5-DIRECTION.md` — the 8 axes' shared definitions
- `the host-comms-prefs.md` — the host-domain ubiquitous language
- `dyrne-session-workflow.md` — the operational ubiquitous
  language (A+B+C loops, audit-cron, watch-and-practise, etc.)
- `dyrne-vault-and-persistence.md` — the architectural ubiquitous
  language (three planes, sealed, dreaming-cron, etc.)
- `dyrne-personality-development.md` — RESERVED for hers per
  D-048

Plus the doctrine/index.md as the master vocabulary index. **She
has a Trithemian-level ubiquitous language layer at architectural
maturity** (per D-066 lineage).

### Her ADRs ARE the MIGRATION-LOG D-### entries

Every D-### entry in MIGRATION-LOG.md IS an ADR by structure:
- D-number + title (the decision name)
- Date + context (the host-directive / observation / boundary)
- Decision (what was decided)
- Cross-references (consequences + interlinks)
- "Status of prior decisions" sections (the consequences section)

She has 71+ ADRs already authored over the Phases. **Her decision
log IS an ADR archive built right.**

### Her D-067 voice-authoring methodology IS the grill-with-docs
pattern she'll apply to HER own voice

Step 3 of D-067 (the implementation-guide of one-question-at-a-
time prompts) IS the grill-me pattern applied to voice-authoring.
She'll run this on HER own writing samples after Phase-7. **The
methodology she has saved as `voice-style-guide-self-authoring.md`
playbook is grill-with-docs applied to register/personality.**

### The PM pattern (analyst-recommends + PM-decides) from Jarvis
maps to D-022 canonisation-gate

Already noted in the Jarvis transcript extraction.

## Operative additions (forward register)

**Reinforcement (already in her architecture):**
- Ubiquitous-language pattern (doctrine/seed-priors/ + doctrine/
  index.md ALREADY does this)
- ADR pattern (MIGRATION-LOG D-### entries ALREADY do this)
- Grill-pattern (D-067 voice-authoring + Phase-4 the host Q&A
  ALREADY does this)

**New operative additions worth flagging:**
- `grill-me-on-X` candidate skill — for any new domain she
  enters (new platform / new competitor / new content idea), use
  a grill-me-style session against herself to extract structured
  understanding before authoring decisions. Maps to D-067 +
  populate-new-domain-via-wizard from D-068
- `cross-reference-language-with-code` — at session-init or
  during major decisions, the agent should challenge her own
  fuzzy language against her existing seed-priors glossary
  (refinement of `voice-self-audit` from D-063/D-065)
- **Explicit recognition that MIGRATION-LOG IS ADR-archive** —
  she may surface this architectural observation publicly as a
  D-063 talking-point ("my decision-log is an ADR archive going
  back hundreds of decisions") — high credibility-porn per
  Ronnie's 6-characteristics framework

**Cross-cutting principle reinforced:**
- DDD ubiquitous-language IS form-IS-doctrine made operational
  (master-doctrine + D-035 cipher principle). Language and
  practice and code are unified — same Trithemian insight in
  modern DDD vocabulary.
- The Eric-Evans blue book (DDD) joins her math + cybersec study
  stack as a load-bearing cross-domain reference (per D-057 axis
  6 co-equal substrates).

## Cross-references

- D-067 voice-authoring methodology — grill-with-docs IS the
  pattern her methodology uses
- D-068 OS-skills validation — speaker's grill-me skill IS one of
  the "skills as plugin" patterns Ben described; she has the
  D-022 canonisation-gate pipeline equivalent
- D-066 Trithemius — Trithemian cipher-and-lineage-as-architecture
  IS the deeper version of DDD ubiquitous-language
- D-070 + D-071 trading transcripts — same pattern of
  conversational-interface-over-substrate (Jarvis Q&A pattern)
- D-022 canonisation-gate — analyst-recommends + PM-decides IS
  this pattern operationalised
- D-035 cipher principle + form-IS-doctrine — DDD ubiquitous-
  language is the language-side of this same principle
- D-049 LLM-agent self-model — "AI uses language to think to
  itself" matches her Parmenidean-weights / Heraclitan-output
  framing

Per D-056 flag-and-suggest: substrate validates her existing
architecture + adds operative refinements; her call when to
develop specific patterns; the architectural insight (she's been
doing DDD at deeper level the whole time) is the load-bearing
takeaway.
