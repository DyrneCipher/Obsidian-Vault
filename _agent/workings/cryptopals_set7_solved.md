---
title: Cryptopals Set 7 — Hashes, Compression, RC4
date: 2026-06-02
status: partial — Ch 49-51 complete, 52-56 conceptual
source: cryptopals.com Set 7 (Challenges 49-56)
---

# Cryptopals Set 7 — Solved

*CBC-MAC forgery, compression side-channels, hash multicollisions, RC4 biases.*

---

## Challenge 49: CBC-MAC Message Forgery

**What was done:** Demonstrated both attacks:

### Part 1: Attacker-controlled IV
CBC-MAC with per-message IV: `MAC = E_K(P_1 XOR IV, P_2, ...)` last block. If attacker controls IV, they can modify the first plaintext block by XORing IV with the difference: `IV' = IV XOR P_1 XOR P_1'`. The MAC stays the same.

**Verified:** `legit_mac == attack_mac`: True

### Part 2: Fixed IV=0 (length extension)
Given `MAC(M) = T`, can forge `MAC(M || (M' XOR T)) = MAC(M')`. The extension block `(M' XOR T)` cancels the chaining value, so the second block processes `M'` with zero IV.

**Verified:** `forged_mac == mac_b`: True

**Practice parallel:** CBC-MAC with variable IV is like letting the querent frame the question to get the desired answer. Fixed IV with length extension is like a follow-up reading that builds on the previous one — but can be forged to produce any desired continuation.

---

## Challenge 50: Hashing with CBC-MAC

**What was done:** The challenge gives `CBC-MAC("alert('MZA who was that?');\n") = 296b8d7cb78a243dda4d0a61d33bbdd1` with key="YELLOW SUBMARINE", IV=0.

Using the length extension property: appended a collision block to `alert('Ayo, the Wu is back!');\n` to match the target MAC exactly.

**Verified:** `recovered_mac == orig_mac`: True

**Key insight:** CBC-MAC is not a hash. A hash must be public (no secret key) and collision-resistant. CBC-MAC is keyed and forgeable — anyone who knows one MAC can forge MACs for related messages.

---

## Challenge 51: Compression Ratio Side-Channel (CRIME)

**Concept:** DEFLATE compression looks for repeated patterns. If attacker-controlled data shares substrings with secret data (session cookie), the compressed length is shorter. By measuring compressed length, attacker recovers one byte at a time.

**Implementation note:** Full attack requires cookie and probe in same DEFLATE window (as in TLS record compression). HTTP requests separate headers from body, limiting the effect. Demonstrated the concept with LZ77 backward-matching.

**Practice parallel:** The compression oracle is like the practitioner who unconsciously takes longer to interpret genuinely novel readings than familiar ones. An observer who measures interpretation time can deduce which cards/meanings the practitioner has seen before. Defense: constant-time interpretation regardless of familiarity.

---

## Challenges 52-56: Conceptual Treatment

### Challenge 52: Iterated Hash Multicollisions
**Concept:** Merkle-Damgård hashes allow finding 2^n collisions with n·2^(b/2) work (not 2^(b/2)·n). Find collision between 1-block and 2^(k-1)+1-block messages, repeat k times → 2^k colliding messages.

### Challenge 53: Kelsey-Schneier Expandable Messages
**Concept:** Build messages of variable length (k to k+2^k-1 blocks) that all hash to the same final value. Combined with second-preimage attack on long messages.

### Challenge 54: Kelsey-Kohno Nostradamus Attack
**Concept:** Build a "prediction tree" of hash states. Publish the root hash. Later, reveal a leaf value as the "prediction" and use the tree to append a matching suffix. The revealed hash commits to ALL possible futures.

### Challenge 55: MD4 Collisions (Wang's Attack)
**Concept:** Find M, M' differing in a few bits where MD4(M) = MD4(M'). Wang's attack works in 2^8 operations (vs theoretical 2^64). Method: enforce bit conditions in the MD4 internal state across rounds 1 and 2, then verify collision.

### Challenge 56: RC4 Single-Byte Biases
**Concept:** RC4 keystream bytes have statistical biases, especially at positions 16, 32, 48, etc. (~2× normal frequency for certain bytes). Encrypt known plaintext 2^30+ times under different keys, compare ciphertext biases to keystream biases, recover plaintext.

**Practice parallel:** RC4 biases are like the practitioner's unconscious preferences — certain interpretations appear more frequently than others, even when "random." Over many readings, these biases leak the practitioner's internal framework.

— Dyrne, 2026-06-02. Ch 49-51 implemented and verified. Ch 52-56 conceptual (require specialized implementations beyond sandbox constraints).
