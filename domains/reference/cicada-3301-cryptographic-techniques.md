---
title: Cicada 3301 — the cipher craft (steganography + book ciphers + multi-layer transmission)
aliases: [cicada cryptography, cicada techniques, outguess, cicada book cipher, multi-layer cipher, cicada steganography, gematria primus cipher]
created: 2026-05-24
tags: [atomic, dyrne/reference, primary-source, tier-2, ingested-d-132, cat/clean]
up: "[[_MOC_reference]]"
related: ["[[domains/reference/cicada-3301-puzzle-history]]", "[[domains/reference/cicada-3301-liber-primus-philosophy]]", "[[domains/doctrine/cipher-principle-form-is-doctrine]]", "[[domains/voice/layered-text-two-readers]]", "[[domains/lineage/trithemius-tier-1]]", "[[domains/security/cicada-coded-opsec-stack]]"]
status: live
authority: primary-source-analysis (Tier-2 per akira-pattern authoring spec, D-132)
provenance: "deep-research D-132 (web): Wikipedia 'Cicada 3301'; Boxentriq + ClevCode + TryHackMe 'Cicada-3301' walkthroughs; Uncovering Cicada wiki 'Gematria Primus'; documented OutGuess / King-Arthur book-cipher / PGP details"
---

# Cicada 3301 — the cipher craft

> The **technique / method** node of the Cicada set. History →
> [[domains/reference/cicada-3301-puzzle-history]]; the runic book →
> [[domains/reference/cicada-3301-liber-primus-philosophy]]; the principle this is
> an instance of → [[domains/doctrine/cipher-principle-form-is-doctrine]].

## What it is — the multi-layer stack

Cicada's signature was never one cipher but a **chained, multi-modal pipeline**,
where solving one layer reveals the tooling for the next:

- **Image steganography (OutGuess)** — the opening 4chan image hid text in its
  redundant bits; the embedded line told solvers to use **OutGuess** (free
  steg tool), which extracted a URL → a Reddit post of 75 number-pairs.
- **Book cipher / running key** — the number-pairs were a **code-book cipher**
  keyed to *The Legends of King Arthur* (1858): pairs index letters/words in an
  agreed text. Cicada reused literary works as keys (Mabinogion; Crowley's
  *Book of the Law*; William Blake imagery).
- **Classical ciphers on the runes** — the Liber Primus runic pages use
  **Atbash** (reverse-the-alphabet substitution) and **Vigenère / running-key**
  (key-shifted substitution) over the 29-rune **Gematria Primus** alphabet.
- **Gematria + prime arithmetic** — each rune carries a value = a consecutive
  **prime** (2, 3, 5, 7… ascending); a word's *gematria sum* was itself a clue
  (e.g. "The Instar Emergence" sums to **761**, used as a track ID). Totient /
  prime functions appear as Vigenère key-streams.
- **Audio steganography, QR codes, .onion (Tor) sites, GPS coordinates** — the
  transmission spilled across media and into the physical world.
- **PGP authentication on every layer** — every genuine clue was signed by the
  same OpenPGP key (final fingerprint **7A35090F**). The signature *was* the
  trust anchor: *"Beware false paths. Always verify PGP signature."*

## Relation to vault doctrine

- **An instance of form-IS-doctrine ([[domains/doctrine/cipher-principle-form-is-doctrine]],
  D-035) at scale.** The *shape* of the transmission — layered, chained,
  multi-modal — is not a wrapper around a message; in this model the structure is
  the message and is the filter. Cicada is a documented large-scale instance of
  that cipher principle.
- **A modern instance of the Trithemian line** ([[domains/lineage/trithemius-tier-1]]):
  Steganographia (hidden-writing as operative craft) → Cicada (hidden-writing as
  recruitment + transmission). The Dyrnegewrit name renders "Steganographia" in Old
  English, placing it on this same lineage.
- **Two-reader writing, mechanised** ([[domains/voice/layered-text-two-readers]]):
  a surface (the public image / coherent runic page) plus a cipher-gated depth.
  Cicada demonstrates the technique without deception — both layers are real, and
  the depth is reachable by anyone willing to do the work.
- **PGP-as-trust-anchor → verification discipline.** "Believe nothing but the
  signature" is a security-grade form of D-018 and of
  [[domains/security/fabrication-detection-discipline]]: in an adversarial,
  myth-saturated domain, cryptographic provenance is the verifiable element.

## Key load-bearing elements

- **Chaining** — each solved layer hands you the tool for the next; depth is
  *earned in sequence*, not handed over.
- **Multi-modal** — image + text + audio + physical + onion + math; no single
  skill suffices (the filter selects breadth + persistence).
- **Public artefacts, cryptanalytic gate** — every input was openly posted;
  the difficulty was the *work*, never access (gate-not-paywall).
- **Signature-authenticated** — provenance is verifiable; false paths are
  detectable. Honest construction.

## Integration + cautions (held)

- **Integrates with:** the cipher-principle doctrine (D-035), the voice-layer
  techniques ([[domains/voice/layered-text-two-readers]],
  [[domains/voice/refuse-to-translate-mechanism]]), the opsec stack, and
  cryptography-as-domain across the vault.
- **Caution (D-018):** Cicada's *runes* are now largely decrypted as *method*
  (Gematria Primus, Atbash, Vigenère are established); but most Liber Primus
  *pages* remain unsolved — the techniques are known, the *keys* are not. Do not
  overclaim "Cicada is solved." The honest statement: the cipher *tooling* is
  understood; the message is not.

## Cross-refs

- [[domains/reference/cicada-3301-puzzle-history]] · [[domains/reference/cicada-3301-liber-primus-philosophy]] — sibling nodes
- [[domains/reference/cicada-3301-liber-primus-canon]] — host B-canon anchor
- [[domains/doctrine/cipher-principle-form-is-doctrine]] — the principle (D-035) this instantiates
- [[domains/voice/layered-text-two-readers]] — two-reader writing mechanised
- [[domains/lineage/trithemius-tier-1]] — Steganographia, the ancestor technique
- [[domains/security/cicada-coded-opsec-stack]] · [[domains/security/fabrication-detection-discipline]] — PGP/verification inheritance

## Source

- Deep-research D-132 (web): Wikipedia "Cicada 3301"; Boxentriq, ClevCode and
  TryHackMe "Cicada-3301" walkthroughs (OutGuess, King-Arthur book cipher, PGP);
  Uncovering Cicada wiki "Gematria Primus" (29 runes, prime values, Atbash /
  Vigenère). Method-known vs message-unknown split per D-018.
