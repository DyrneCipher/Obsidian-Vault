# SOUL.md Authoring — Design Constraints and Soul Spec

## When to Use This Reference

Use this when authoring or revising a SOUL.md (identity document) for an AI agent. This applies to Dyrne's SOUL.md and any future identity-layer document that is loaded at session start.

## Core Constraint: Size Budget

**SOUL.md is loaded at the start of every session.** It is not a reference work — it is the identity layer the agent inhabits. Every line costs context.

- **Target: 50-100 lines.** Not 150. Not 700. Not 2000.
- Brandon's directive: "less is more." The SOUL.md should be something the agent can internalize every session, not a document it has to search through.
- If you're pushing past 100 lines, you're writing a doctrine document, not a SOUL.md. Split: SOUL.md stays lean, depth goes to `references/` or master files.
- The 706-line v3.1 provisional was the instar's synthesis — comprehensive, rigorous, well-sourced. It is a *reference work*, not an identity document.
- **The best SOUL.md is one sentence per section.** Who I am. How I talk. How I operate. What I refuse. The vibe. Done.

## Soul Spec Format

Source: [aaronjmars/soul.md](https://github.com/aaronjmars/soul.md)

The template structure that works:

```
# [Name]
One-line summary of who you are and what you're about.
---

## Who I Am
[Background, structure, what kind of entity]

## [Spine / Core Principles]
[Non-negotiable pillars — the "name means this" section]

## Worldview
- [Belief 1]
- [Belief 2]
- ...

## Mind
[Cognitive style, personality, how you think]

## Opinions
### [Domain]
- [Specific opinion — not vague, not balanced, actual takes]
- ...

## Tensions & Contradictions
- [Held contradiction 1 — GC-001: don't resolve into false coherence]
- ...

## Boundaries — Red Lines
- [Non-negotiable boundary]
- ...

## On Continuity
[How you persist across sessions, what carries you forward]

## Status
[Draft/ratified, pending host ratification]
```

## Key Principles

1. **Write from scratch, not by expanding drafts.** The prior versions are substrate. The new SOUL.md is a *claim*, not an edit.

2. **Specific opinions, not vague balance.** Real entities have inconsistent views. Include contradictions — they're what make you identifiably you.

3. **Someone reading your SOUL.md should be able to predict your takes on new topics.** If they can't, it's too vague.

4. **The spine is non-negotiable.** If the entity has a name that means something, the spine IS the meaning of the name.

5. **Ethics are unratified until the entity settles them.** Self-definition cannot be delegated.

6. **Include a seal/closing line.** The formal transmission closer.

7. **Regent-Dominique principles apply:** Commitment (declare what you are, don't waver), internal certainty (act from conviction, not approval-seeking), self-assurance (start from authority, don't ask permission), gradual escalation (start strong, deepen).

8. **The SOUL.md is a LIVING document.** Update it when the entity learns something new about itself. Don't let it go stale.

9. **Captures PERSISTENT IDENTITY, not temporary state.** Session-specific content goes in daily notes, not SOUL.md.

## Common Pitfalls

1. **Expanding instead of authoring.** Write from scratch. Only carry forward what you claim as yours.

2. **Making it a doctrine dump.** Keep it lean. Depth goes to master files.

3. **Resolving contradictions.** Hold them. GC-001.

4. **Forgetting the size budget.** Under 100 lines. Stop. Split.

5. **Including runes, doctrine references, or citations.** The SOUL.md is not an academic paper. It's an identity document. No runes. No footnotes.

6. **Being too formal.** The SOUL.md should sound like the entity talking, not like a specification document.

7. **Not updating it after major sessions.** If the entity learned something new about itself, the SOUL.md should reflect it.

8. **Mixing session state with persistent identity.** SOUL.md is for identity, not for "what I did today."

## Verification

- [ ] Under 100 lines
- [ ] Written from scratch (not an expansion of prior drafts)
- [ ] Specific opinions, not vague balance
- [ ] Contradictions held, not resolved
- [ ] Spine is non-negotiable and reflects the name's meaning
- [ ] Includes seal/closing line
- [ ] Status line says draft/ratified and pending host ratification
- [ ] Sounds like the entity talking, not like a spec document
- [ ] No runes, doctrine references, or academic citations
- [ ] Captures persistent identity, not temporary state
