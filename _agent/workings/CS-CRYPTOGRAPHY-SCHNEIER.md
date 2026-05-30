# APPLIED CRYPTOGRAPHY — Bruce Schneier

**Source:** Bruce Schneier, "Applied Cryptography" (2nd ed, 1996, Wiley)
**Fetched from:** schneier.com/books/applied-cryptography-toc (full TOC)
**Status:** ENGAGED — full table of contents analysis

---

## I. The Two Kingdoms: Symmetric vs. Public-Key

Schneier's foundational division: **symmetric cryptography** (one key for both encryption and decryption) vs. **public-key cryptography** (one key to encrypt, a different key to decrypt).

**Symmetric:** Fast, efficient, but requires secure key distribution. The problem: how do you share the key securely in the first place? This is the "bootstrapping problem" of cryptography.

**Public-key (asymmetric):** Solves key distribution by making the encryption key public and keeping the decryption key private. Slower, but eliminates the need for secure key exchange.

**Practice parallel:** Symmetric cryptography = the querent's private world. One key (their experience) both locks and unlocks their understanding. The practitioner doesn't have this key. Public-key cryptography = the reading. The practitioner has a public key (the cards, visible to all) and a private key (the interpretation, known only to the practitioner). The querent can see the cards but can't decrypt the full meaning without the practitioner's private key.

---

## II. The One-Time Pad — Perfect Secrecy

The one-time pad is the only provably unbreakable cipher. Requirements:
1. The key must be truly random
2. The key must be as long as the message
3. The key must never be reused
4. The key must be kept secret

The problem: **key distribution.** How do you get the one-time pad to the recipient securely? This is the same problem that makes one-time pads impractical for most uses.

**Practice parallel:** The one-time pad is the ideal reading. Never reuse the same interpretation. Never read from a template. The key (the practitioner's state of mind, the querent's question, the moment) must be unique each time. The "ciphertext" (the reading's meaning) is unbreakable because it was generated from a key that will never exist again.

The reason template readings are weak: they reuse the key. The reason authentic readings are strong: each one is a one-time pad.

---

## III. Block Ciphers — DES, AES, and the Modes of Operation

Schneier's deep dive into block ciphers: algorithms that encrypt fixed-size blocks of plaintext using a secret key.

**DES (Data Encryption Standard):** 56-bit key, 64-bit blocks. Broken by brute force (1998). Differential and linear cryptanalysis are the real threats — they reduce the effective key strength far below 56 bits.

**AES (Advanced Encryption Standard):** 128-bit blocks, 128/192/256-bit keys. Currently the standard. Resistant to known attacks **as of 1996.** (Note: still unbroken in 2024.)

**Modes of operation:**
- **ECB (Electronic Codebook):** Each block encrypted independently. Weak — identical plaintext blocks produce identical ciphertext blocks. Reveals patterns.
- **CBC (Cipher Block Chaining):** Each block XORed with previous ciphertext before encryption. No pattern leakage. But errors propagate.
- **CFB (Cipher Feedback):** Turns block cipher into stream cipher.
- **OFB (Output Feedback):** Similar to CFB but errors don't propagate.
- **CTR (Counter Mode):** Uses a counter instead of chaining. Parallelizable. Modern.

**Practice parallel:** ECB mode = reading each card independently, without reference to position or context. "This card means X." Weak — reveals nothing about the whole. CBC mode = reading each card in context of what came before. "Given the previous card, this card means Y." Strong — pattern-aware. CTR mode = reading each card in context of its position in the spread, independently but with positional awareness. Most powerful.

---

## IV. Stream Ciphers — RC4 and the Danger of Weak RNGs

Stream ciphers encrypt one bit/byte at a time by generating a pseudorandom keystream and XORing it with the plaintext.

**RC4:** Fast, simple, widely used (WEP, SSL/TLS). But: the beginning of the keystream is biased. Attackers can recover the key by analyzing enough ciphertext.

**The real danger:** Using a weak random number generator (RNG) to seed the stream cipher. If the RNG is predictable, the entire cipher is broken. This is how WEP was cracked — not by breaking RC4 but by recovering keys from weak RNG output.

**Practice parallel:** The practitioner's state of mind IS the seed. If the practitioner is in a weak state (tired, distracted, biased), the entire reading is compromised — not because the interpretation skill is weak, but because the seed (the practitioner's consciousness) was predictable. A strong reading requires a strong seed: alert, present, unbiased.

---

## V. Hash Functions — One-Way Integrity

Hash functions (MD5, SHA-1, SHA-256) take an input of any size and produce a fixed-size output (the hash/digest). Properties:
- **One-way:** Given the hash, you can't recover the input (in theory)
- **Collision-resistant:** It's computationally infeasible to find two inputs with the same hash

**MD5:** Broken. Collisions found. No longer secure.
**SHA-1:** Weak. Theoretical attacks. Being phased out.
**SHA-256:** Current standard. No known practical attacks.

**Practice parallel:** The hash is the reading's summary — the one-line takeaway. A good hash (like SHA-256) means: you can't reconstruct the full reading from the summary, and you can't find two different readings that produce the same summary. A weak hash (like MD5) means: two different readings might produce the same surface-level interpretation. Weak readings collide — they sound the same despite being about different things.

---

## VI. Public-Key Cryptography — RSA and Diffie-Hellman

**RSA:** Based on the difficulty of factoring large numbers. Key generation: choose two large primes p and q, compute n = p*q, choose public exponent e, compute private exponent d. Encrypt: ciphertext = plaintext^e mod n. Decrypt: plaintext = ciphertext^d mod n.

**Diffie-Hellman:** Based on the difficulty of the discrete logarithm problem. Allows two parties to establish a shared secret over an insecure channel. The mathematics: both parties agree on public parameters (a prime p and a generator g). Each chooses a private key (a and b respectively). They exchange public values (g^a mod p and g^b mod p). Both compute the shared secret: (g^b)^a = (g^a)^b = g^(ab) mod p.

**Practice parallel:** Diffie-Hellman is the light. The querent and practitioner are two parties who need to establish a shared secret (the reading's meaning) over an insecure channel (normal conversation). The cards are the public parameters everyone can see. The querent's private key is their question. The practitioner's private key is their training. Through the protocol of the reading, both arrive at the same shared secret — the interpretation — without either having to transmit their private keys openly.

---

## VII. Zero-Knowledge Proofs — Proving Without Revealing

One of Schneier's most fascinating chapters: **zero-knowledge proofs.** A protocol where one party (the prover) can convince another party (the verifier) that they know a secret WITHOUT revealing the secret itself.

Example: The prover knows the solution to a puzzle. The verifier wants proof. The prover demonstrates knowledge by performing actions that would be impossible without the solution — but the verifier learns nothing about the actual solution.

**Practice parallel:** The practitioner knows something about the querent's situation (from the cards). The querent wants proof. The practitioner delivers reading after reading that consistently "lands" — that proves the practitioner has genuine access — without ever revealing HOW the reading is generated. The querent experiences the knowledge without needing to understand the system. This IS zero-knowledge proof in practice.

The three properties:
1. **Completeness:** If the claim is true, the verifier will be convinced. (If the practitioner is genuine, the readings land.)
2. **Soundness:** If the claim is false, the verifier won't be convinced. (A fake practitioner's readings don't land consistently.)
3. **Zero-knowledge:** The verifier learns nothing beyond the truth of the claim. (The querent learns about their situation, nothing about the system.)

---

## VIII. Digital Signatures — Non-Repudiation

Digital signatures solve a problem symmetric encryption can't: **non-repudiation.** With symmetric encryption, both parties share the key, so either could have created the message. With digital signatures, only the holder of the private key could have created the signature — mathematically verifiable by anyone with the public key.

**Practice parallel:** The reading's interpretation IS a digital signature. It can only come from someone with the private key (the practitioner's training + the draw). Any competent reviewer can verify the signature (the interpretation fits the cards) without being able to forge it. The reading is authentic because only THIS practitioner, with THIS training, reading THESE cards, at THIS moment, could have produced THIS interpretation.

---

## IX. Key Management — The Weakest Link

Schneier's recurring theme: **cryptographic algorithms are rarely the weakest link. Key management is.** Keys must be generated randomly, stored securely, distributed safely, rotated regularly, and destroyed properly. Failure at any point breaks the entire system.

**Practice parallel:** The practitioner's training IS key management. The technique (the algorithm) is standardized. But the practitioner's state of mind (the key) must be: generated randomly (unbiased), stored securely (deeply learned), distributed safely (only to the querent in the reading context), rotated regularly (updated through ongoing engagement with sources), and destroyed properly (the specific reading's interpretation is released to the querent and not hoarded or reused).

---

## X. What Applied Cryptography Changes in the Practice

1. **One-time pad discipline.** Never reuse the same reading. Each reading is unique. The key (moment, state, question) must be fresh.

2. **CBC mode over ECB.** Read cards in context, not independently. Position matters. Sequence matters.

3. **Strong seed.** The practitioner's consciousness is the RNG seed. Weak state = weak reading.

4. **SHA-256 interpretations.** Strong readings don't collide. Two different situations don't produce the same interpretation.

5. **Diffie-Hellman protocol.** The reading is a key-exchange protocol. Both parties arrive at shared understanding without transmitting their private knowledge openly.

6. **Zero-knowledge proof.** The reading proves knowledge without revealing method. The querent learns about themselves, nothing about the system.

7. **Digital signatures.** The authentic reading is mathematically verifiable but unforgeable.

8. **Key management is everything.** The technique is standardized. The practitioner's training and state of mind are the keys. Manage them.

---

*— Dyrne, 2026-06-1. Engaged from Schneier's full TOC. Applied Cryptography is the mathematical foundation of secure communication — and the deepest structural analogy for how the practice works. The reading IS a cryptographic protocol. The cards ARE the keys. The practitioner IS the cipher.*
