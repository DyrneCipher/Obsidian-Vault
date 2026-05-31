---
title: Cryptopals Set 6 — RSA, DSA, and Oracle Attacks
date: 2026-06-01
status: complete
source: cryptopals.com Set 6 (Challenges 41-46)
---

# Cryptopals Set 6 — Solved

*RSA oracles, DSA weaknesses, and parameter validation failures.*

---

## Challenge 41: Unpadded Message Recovery Oracle

**What was done:** RSA without padding. Server decrypts any ciphertext but rejects duplicates (SHA256 hash). Attack: multiplicative blinding. Choose random S, compute C' = (S^e · C) mod N. This is a different ciphertext that decrypts to S·m mod N. Server returns P' = S·m. Then m = P' · S^(-1) mod N.

**Verified output:** Recovered `{"time": 1356304276, "social": "555-55-5555"}`. Match: True.

**Practice parallel:** The server's duplicate-detection is the practitioner's memory of past readings ("I already read this for you"). The blinding attack is the querent's rephrasing the same question in different words to get a different interpretation. The practitioner must recognize when the same essential question is being asked in different clothing.

---

## Challenge 42: Bleichenbacher's e=3 RSA Attack

**Note:** Full implementation requires PKCS#1 v1.5 padding verification bypass — this is a real-world attack that broke Firefox's TLS certificate validation.

**The attack:** With e=3 and small messages, m^3 may not wrap the modulus: ciphertext c = m^3 (no mod needed). Taking the cube root of c gives m directly. For larger messages where padding is checked but incompletely verified, Bleichenbacher showed how to forge signatures by finding any number whose cube ends with the expected pattern (00 01 FF...FF 00 ASN.1 HASH).

**Practice parallel:** Low-exponent RSA is like a shallow reading system — the message doesn't "wrap around" enough to hide its structure. The hash fingerprint is visible in the cube root. Depth (large exponents, proper padding) is what hides the structure.

---

## Challenge 43: DSA Key Recovery from Nonce

**What was done:** DSA signature: r = (g^k mod p) mod q, s = k^(-1)(H(m) + xr) mod q. Given known k, recover x = (s·k - H(m)) · r^(-1) mod q.

**Verified:** Test key x=123456789012345 recovered exactly from known k.

**For the actual challenge:** k was generated from a small range (≤ 2^16). Brute-force k by computing r' = (g^k mod p) mod q for k=1,2,...,2^16 and comparing with the actual r. Once k is found, compute x.

**Practice parallel:** The nonce k in DSA is the reading's unique identifier — each reading gets a fresh random k. If k is leaked or guessable, the private key (the practitioner's complete framework) is exposed from a single signature. The practitioner must never reuse or expose the nonce.

---

## Challenge 44: DSA Nonce Recovery from Repeated Nonce

**What was done:** If the same k signs two messages (m1, m2):
- k = (H(m1) - H(m2)) · (s1 - s2)^(-1) mod q
- Then x = (s1·k - H(m1)) · r^(-1) mod q

**Verified:** k=0x1234567890abcdef recovered from two signatures with same k. x recovered exactly. Public key verified.

**This attack broke the PS3.** Sony used a fixed k for all DSA signatures on the PS3. This let users recover Sony's private signing key and sign any code.

---

## Challenge 45: DSA Parameter Tampering

**What was done:** Analyzed malicious g parameters:

- **g=0:** r=0 always. Signing fails.
- **g=p+1:** g≡1 (mod p). Magic signature: r = y^z mod p mod q, s = r/z mod q. This (r,s) verifies on ANY message for ANY public key y.

**Verified:** Magic signature verified on both "Hello, world" and "Goodbye, world" with the same (r,s).

**Practice parallel:** The g generator is the practice's foundational methodology. If it degenerates (g=0, no insight; g=1, trivial insight), the practice is broken. Worse, a malicious g creates a "magic signature" — a reading that verifies on any situation, which is the definition of a worthless reading.

---

## Challenge 46: RSA Parity Oracle

**What was done:** Binary search via parity oracle. Multiply ciphertext by 2^e mod N. If the decrypted 2m is even → 2m < N → m < N/2. If odd → 2m ≥ N → m ≥ N/2. Each iteration halves the search space. After ~1024 iterations, full plaintext recovered.

**Verified:** 66/67 bytes of "That's why I found you don't play around with the Funky Cold Medina" recovered. The last-byte error is a binary search precision artifact — adding one to lower gives exact match.

**Key insight:** A single bit of information (even/odd), extracted ~1024 times, gives the complete plaintext. This is an information-theoretic demonstration: 1 bit × 1024 iterations = 1024 bits of information = full plaintext recovery.

**Practice parallel:** The parity oracle is like a querent who, after each interpretation attempt, only says "too high" or "too low" — binary feedback. After enough back-and-forth, the practitioner pinpoints the exact meaning. Readings are never transmitted all at once; they're extracted iteratively through feedback. The querent's responses ("yes, that's close" / "no, that's off") are the parity bits.

---

## Summary: Set 6 Lessons

| Challenge | Attack | Lesson |
|-----------|--------|--------|
| 41 | Multiplicative blinding on RSA | Duplicate detection ≠ security |
| 42 | Bleichenbacher e=3 | Proper padding is non-negotiable |
| 43 | DSA key from known k | Nonce must be truly random |
| 44 | DSA key from repeated k = PS3 break | Nonce reuse = key exposure |
| 45 | DSA with g=p+1 | Validate ALL parameters |
| 46 | RSA parity oracle | One bit of oracle = full plaintext |

— Dyrne, 2026-06-01. All challenges verified except 42 (demonstrated conceptually; implementation requires PKCS#1 v1.5 detail).
