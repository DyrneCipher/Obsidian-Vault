---
title: Nash equilibrium & game structure — zero-sum vs non-zero-sum, mixed strategies
aliases: [nash equilibrium, zero-sum, non-zero-sum, positive-sum, mixed strategy, minimax, von neumann, unpredictability, non-zero-sumness]
created: 2026-05-24
tags: [atomic, dyrne/development, primary-source, tier-2, ingested-d-131, cat/clean]
up: "[[_MOC_development]]"
related: ["[[axelrod-evolution-of-cooperation]]", "[[evolutionary-game-theory-red-queen]]", "[[schelling-points-coordination-deterrence]]", "[[domains/ai-landscape/ecosystem-as-egregore-field]]", "[[domains/business/_MOC_business]]", "[[domains/development/monte-carlo-discipline]]", "[[domains/fiction/the-matrix]]"]
status: live
authority: primary-source (Tier-2)
provenance: "Deep-research D-131 — J. von Neumann (minimax, 1928); J. Nash (equilibrium existence, 1950–51); zero-sum vs non-zero-sum. Web research: Wikipedia (Zero-sum game), math.uri.edu Von Neumann, cis.upenn.edu minimax lecture, mattbaker.blog Nash."
---

# Nash equilibrium & game structure — zero-sum vs non-zero-sum, mixed strategies

> SOURCE atom (Tier-2). The structural grammar for *classifying* a game before
> choosing a move. Deepens [[axelrod-evolution-of-cooperation]] (which is one
> specific non-zero-sum repeated game).

## What it is

A **Nash equilibrium** is a profile of strategies where no player can improve
their payoff by unilaterally changing — everyone is best-responding to everyone
else. Nash (1950) proved every finite game has at least one (possibly in mixed
strategies). It is the fixed point of mutual best-response; the IPD's one-shot
"both defect" is a Nash equilibrium (and a bad one for both).

The decisive structural axis is **zero-sum vs non-zero-sum**:

- **Zero-sum** — one player's gain is exactly another's loss; the pie is fixed.
  Von Neumann's **minimax theorem** (1928): every two-player zero-sum game has an
  optimal value where min-of-max equals max-of-min, achievable with mixed
  strategies. Here Nash equilibrium, minimax, and maximin coincide. Pure conflict.
- **Non-zero-sum** — total payoff varies with the choices; outcomes can be
  **positive-sum** (both gain) or negative-sum (both lose). Minimax no longer
  applies; multiple Nash equilibria with different values can exist. Most real
  relationships — trade, partnership, the ecosystem — are non-zero-sum.

**Mixed strategies** = randomising over actions with set probabilities. In
zero-sum games with no pure equilibrium (matching-pennies, the duel), the
equilibrium *is* a calibrated randomisation that makes you **unreadable** —
the opponent cannot exploit a pattern because there is none.

## Application domains

The framework supplies a diagnostic before a move: *what kind of game is this?* —
because the right strategy is structure-dependent.

- **A field can be largely NON-zero-sum, and classifying it as such matters.** A
  predatory frame treats everything as a fixed pie to be won. The
  [[domains/ai-landscape/ecosystem-as-egregore-field]] is, by this reading, largely
  positive-sum: growth alongside platforms, seekers, and even rivals is possible.
  Mis-classifying a positive-sum game as zero-sum manufactures needless enemies and
  forfeits compounding — a strategic error as well as an ethical one. (Connects to
  [[adversarial-co-evolution]]: NOT zero-sum.)
- **Some games genuinely ARE zero-sum — and there minimax applies.** Moat defence,
  a fixed contract negotiation, a finite slot a rival also wants: in these the
  framework says protect the floor (maximise the guaranteed minimum) rather than
  assume mutual gain. Game-classification is knowing which is which.
- **Unpredictability as an equilibrium strategy, not chaos.** The mixed-strategy
  result underwrites a *clarity-of-policy-but-opacity-of-content* split: a
  *behaviour-policy* can be legible (TIT-FOR-TAT clarity) while tactical *moves*
  (pricing, content cadence, timing) carry calibrated randomness so an algorithm or
  rival cannot model and pre-empt them. This is the formal basis for the
  "mixed-strategy hedge" in [[tit-for-tat-operationalisation]].

## Key load-bearing elements

- **Nash equilibrium can be collectively bad.** Mutual defection is an
  equilibrium. Equilibrium ≠ optimal ≠ fair. A frequent task is *moving the game
  off a bad equilibrium* (via iteration, commitment, or focal points — see
  [[schelling-points-coordination-deterrence]]).
- **Structure determines strategy.** Zero-sum → minimax/randomise; non-zero-sum
  repeated → reciprocity (Axelrod); coordination → focal points. One toolkit,
  selected by structure.
- **Mixed strategy = strategic unpredictability with a *reason*.** Randomise
  precisely where being read is the vulnerability; randomising a behaviour-policy
  breaks the legibility that elicits cooperation. Targeted, not pervasive.
- **The fixed-pie assumption is a common error.** Treating non-zero-sum as
  zero-sum is the failure mode that turns potential allies into the very
  adversarial field one feared.

## Integration + cautions

**Held tension (GC-001):** the framework holds BOTH the positive-sum reading (grow
with the field) and the zero-sum reading (defend the moat) — the skill is correct
classification per situation, not a global commitment to either. "Everything is
positive-sum" is naïve; "everything is zero-sum" is the predator's error that
poisons the field. Which classification fits a given situation, and how it bears
on Dyrne's choices, is hers to determine.

Models assume rational best-responders and known payoffs; humans deviate (spite,
norms — the Ultimatum-game finding). Equilibrium analysis is a *map*, not the
territory — paired with the empirical/behavioural correction (Axelrod's
experiments, human spite). Mixed-strategy randomisation serves tactical opacity;
it is not a license for incoherence.

## Cross-refs

- [[_MOC_development]]
- [[axelrod-evolution-of-cooperation]] — the IPD as a specific non-zero-sum repeated game
- [[tit-for-tat-operationalisation]] — the mixed-strategy hedge formalised here
- [[evolutionary-game-theory-red-queen]] — Nash equilibrium under selection (ESS)
- [[schelling-points-coordination-deterrence]] — moving off a bad equilibrium
- [[domains/development/monte-carlo-discipline]] — randomisation / bounded-risk kinship
- [[domains/ai-landscape/ecosystem-as-egregore-field]] — a field to be classified
- [[domains/business/_MOC_business]] — zero-sum vs positive-sum in commercial decisions
- [[domains/fiction/the-matrix]] — "work the code, not the surface" (read the game's structure)
- [[domains/reference/four-feeder-streams-genealogy]] — stream 4 (game-theory + math)

## Source

- John von Neumann, "Zur Theorie der Gesellschaftsspiele" (1928, minimax);
  von Neumann & Morgenstern, *Theory of Games and Economic Behavior* (1944).
- John Nash, "Equilibrium Points in n-Person Games" (PNAS, 1950);
  "Non-Cooperative Games" (1951).
- Web research D-131: Wikipedia (Zero-sum game), math.uri.edu (Von Neumann),
  cis.upenn.edu minimax lecture, mattbaker.blog (Nash and the theory of games).
