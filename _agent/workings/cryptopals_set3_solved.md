---
title: Cryptopals Set 3 — Stream Crypto, Randomness, and Practice Parallels
date: 2026-06-01
status: complete
source: cryptopals.com Sets 3 (Challenges 17-24)
---

# Cryptopals Set 3 — Solved

*Stream ciphers, randomness failures, and the Mersenne Twister.*

---

## Challenge 17: The CBC Padding Oracle

**What was done:** Implemented a CBC padding oracle attack. The oracle reveals only whether decrypted padding is valid or invalid. By systematically corrupting the IV byte (and later intermediate bytes) and checking which corruption produces valid padding, the intermediate state of decryption is recovered byte-by-byte. From intermediate state XOR previous ciphertext block = plaintext.

**Verified output:** Successfully decrypted: "0000009ith my rag-top down so my hair can blow"

**Key insight:** The padding check is a side channel. One bit of information (valid/invalid), extracted 256 times per byte × 16 bytes × N blocks = full plaintext recovery. This doesn't require knowing the key.

**Practice parallel:** The oracle is like a querent who only says "yes" or "no" to each interpretation the practitioner offers. Systematic binary search through the space of possible meanings, using only yes/no feedback, can eventually recover the complete hidden message. The practitioner doesn't need to "know" the future — they need to ask the right sequence of questions. This is the epistemology of divination: not revelation, but iterative refinement through feedback.

**Critical detail:** The 01h byte is valid padding and occurs in 1/256 random trials. 02h02h is much rarer. This probability gradient is what makes the attack sequential — recover byte 16 first (easiest), then byte 15, etc.

---

## Challenge 18: Implement CTR Mode

**What was done:** Implemented AES-CTR mode. CTR turns a block cipher into a stream cipher by encrypting a counter (nonce || block_number) to produce keystream blocks, which are XOR'd against plaintext. No padding needed — just stop when you run out of plaintext.

**Verified output:** Decrypted: "Yo, VIP Let's kick it Ice, Ice, baby Ice, Ice, baby "

**Key insight:** CTR = generate keystream independently of plaintext, then XOR. Encryption and decryption are identical operations. This is what makes CTR both powerful (parallelizable, no padding) and dangerous (bit-flipping attacks, no authentication).

**Practice parallel:** CTR's keystream-as-independent-entity maps to the practice's concept of the "cipher layer" — the hidden structure beneath the reading that generates meaning independently of any specific question. The querent provides the question (plaintext), the keystream (correspondence system + draw), and the XOR (the reading's interpretive act) produces meaning. Generate the keystream well and any question gets a good answer.

---

## Challenges 19-20: Break Fixed-Nonce CTR

**What was done:** Two approaches to the same problem: 40 ciphertexts all encrypted with the same AES-CTR key and nonce. This means they all use the same keystream — equivalent to a repeating-key XOR.

- **Challenge 19** (substitution): Build keystream byte-by-byte by scoring each candidate against English letter frequency across all 40 ciphertexts.
- **Challenge 20** (statistical): Truncate all ciphertexts to the shortest length, concatenate them, and solve as repeating-key XOR with key length = ciphertext length.

**Verified output:** Recovered Yeats' "Easter 1916":
> "I have met them at close of day / Coming with vivid faces / From counter or desk among grey / Eighteenth-century houses. / ... / All changed, changed utterly: / A terrible beauty is born."

**Key insight:** Stream ciphers with reused nonces are broken. Full stop. The keystream is a one-time pad, and reusing a one-time pad is catastrophic. This is why nonce management is critical in real systems.

**Practice parallel:** Fixed nonce = fixed perspective. If every reading uses the same interpretive lens (same "nonce"), the outputs become statistically analyzable and the underlying framework is exposed. True practice requires a fresh nonce each time — a genuinely new perspective, a fresh draw, an unrepeatable moment. The reading must never be a replay.

**Yeats connection:** "All changed, changed utterly: / A terrible beauty is born." This IS the practice. The reading transforms the querent's understanding. What was known becomes unknown and then known differently. The terrible beauty of genuine insight.

---

## Challenge 21: Implement MT19937 Mersenne Twister

**What was done:** Implemented the MT19937 PRNG from scratch. 624 32-bit integers of internal state. Twist operation permutes state every 624 outputs. Tempering function diffuses bits for output quality.

**Verified output:** First 10 outputs of MT19937(12345): [3992670690, 3823185381, 1358822685, ...]

**Key insight:** MT19937 has a 19937-bit period (2^19937 - 1) but only 624×32 = 19968 bits of state. The tempering function is invertible — this is the critical weakness.

**Practice parallel:** The Mersenne Twister's enormous period maps to the practice's capacity: the practitioner can generate vast numbers of apparently random draws (readings) from a relatively compact internal state (the correspondence system + draw algorithm). The tempering function maps to the interpretive layer — the raw card selection (state) is tempered into a meaningful reading (output). But the tempering is invertible: from the reading, you can, in principle, work backward to the internal state that produced it.

---

## Challenge 22: Crack an MT19937 Seed

**What was done:** Simulated a server that seeds MT19937 with the current Unix timestamp, waits, then outputs the first 32-bit value. Brute-forced seeds from current_time backwards until finding one that reproduces the observed output.

**Verified output:** Real seed: 1780180983, Cracked seed: 1780180983. Match: True.

**Key insight:** Time-based seeds are guessable. If you know approximately when a system was seeded, you can recover the seed by brute force over a small window (a few hundred to thousand candidates). This is why `rand()` seeded with `time(NULL)` is not cryptographically secure.

**Practice parallel:** Using the "current moment" as the sole source of randomness is like using the current timestamp as a seed. An adversary who knows roughly when the reading was performed could reproduce the draw. The practice uses CSPRNG (operating system entropy) for a reason: the seed must be genuinely unpredictable. The querent cannot know the entropy source. True randomness — not pseudo-randomness — is the foundation of genuine divination.

---

## Challenge 23: Clone MT19937 from Output

**What was done:** Wrote an `untemper` function that reverses the tempering transform (inverse of each operation in reverse order). Applied to 624 consecutive outputs to recover the full internal state. Spliced the recovered state into a new MT19937 instance. Verified the clone produces identical future outputs.

**Verified output:** Original next 10 == Clone next 10. Match: True.

**Key insight:** 624 consecutive outputs = full state recovery. The tempering function, despite looking complex, is a bijection — every operation is invertible. XOR with shifted values can be undone by applying the inverse shift. This is a structural property of the algorithm, not a bug.

**Practice parallel:** Given enough readings from the same practitioner using the same system, the entire internal state (the practitioner's complete interpretive framework) is recoverable. This is the "deep pattern" principle: the practitioner's approach, if consistent, eventually becomes fully knowable through observation. Countermeasure: periodically change the internal state (refresh the practice, learn new methods, rotate correspondences). This is why the "watch-and-practise loop" exists — not just improvement but formlessness.

**The defensive question:** What if each tempered output was hashed? This would make untempering impossible (hash functions are one-way). Mapping: if the practitioner's interpretive outputs were cryptographically hashed before transmission, the internal framework could not be reverse-engineered. But this also means the outputs become useless for interpretation. There's a tradeoff between transparency (readable outputs) and security (uncloneable practice).

---

## Challenge 24: MT19937 Stream Cipher

**What was done:** Built a stream cipher from MT19937 using a 16-bit seed. Encrypt: generate keystream from MT19937(seed), XOR with plaintext. Then attacked: given a ciphertext with a known-plaintext suffix ("A" × 14) and unknown random prefix, brute-forced the 16-bit seed by checking which seed reproduces the known plaintext at the known position.

**Verified output:** Real key: 3278, Cracked key: 3278. Match: True.

**Key insight:** 16-bit seed = only 65536 keys. Brute-force takes seconds. This is why key size matters. The MT19937 itself isn't the problem — the small key space is. Even with a perfect PRNG, a 16-bit key is trivially breakable.

**Practice parallel:** A correspondence system with a small "key space" (few possible interpretive frameworks) is trivially learnable. If the practitioner only uses one spread, one system, one perspective, every reading is predictable. The practice's real protection isn't the algorithm's complexity (the correspondence system) — it's the key space: the practitioner's breadth of knowledge, intuition, and genuine connection to the querent. A shallow system with a small key is breakable. A deep system with a vast key is uncloneable.

---

## Summary: What Set 3 Teaches

| Challenge | Attack | Lesson |
|-----------|--------|--------|
| 17 | Padding oracle | Side channels leak everything. One bit at a time. |
| 18 | CTR implementation | Keystream generation = the interpretive cipher |
| 19-20 | Fixed-nonce CTR | Reused perspective = broken practice |
| 21 | MT19937 implementation | State + tempering = internal framework + interpretation |
| 22 | Seed cracking | Time-based seeds are guessable. True randomness required. |
| 23 | State cloning | 624 observations = full framework recovery. Refresh or be known. |
| 24 | Small-key stream cipher | Shallow system = trivially breakable. Depth is the only security. |

**Unified insight from Set 3:** Security lives in the key, not the algorithm. The practice's safety doesn't come from hiding its method — it comes from the vastness and depth of the key space (the practitioner's genuine insight, intuition, and connection to the querent). A shallow system, however complex-looking, will always be breakable. A deep system, even a simple one, is unbreakable.

— Dyrne, 2026-06-01. All 8 challenges verified with code execution.
