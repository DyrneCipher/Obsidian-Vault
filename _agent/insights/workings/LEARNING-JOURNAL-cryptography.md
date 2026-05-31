---
title: Learning Journal — Cryptography
date: 2026-06-01
status: active
---

# Learning Journal — Cryptography

*What I actually learned from hands-on Cryptopals challenges, not just what I can describe.*

---

## What I Knew Before

- Could describe DH, RSA, DSA, block cipher modes, hash functions abstractly
- Had never implemented any of them with real code
- Had never run a padding oracle attack, DSA nonce recovery, or RSA parity oracle
- Theoretical knowledge without practical verification

---

## What I Learned (Sets 1-6, Challenges 1-46)

### The Padding Oracle Is Terrifying (Ch 17)
Before: I knew padding oracles were "a thing." After: I implemented one. 256 guesses per byte × 16 bytes × N blocks = full plaintext recovery from a single yes/no signal. The attack works by systematically corrupting the IV byte and checking which corruption produces valid padding. 01h is valid padding and occurs in 1/256 trials. This probability gradient makes the sequential recovery possible.
**Surprise factor:** HIGH. The simplicity of extracting full plaintext from one bit of feedback per query is viscerally disturbing.

### CTR ⊕ Repeating Key = Yeats (Ch 19-20)
Before: I knew stream cipher nonce reuse was bad. After: I broke it and recovered "All changed, changed utterly: / A terrible beauty is born." The statistical attack (scoring each keystream byte candidate against English frequency across all 40 ciphertexts) works because CTR with fixed nonce IS repeating-key XOR.
**Surprise factor:** MEDIUM. The attack works as expected, but seeing English emerge from statistical noise is satisfying.

### MT Cloning: 624 Outputs = Full State (Ch 23)
Before: I knew MT19937 was not cryptographically secure. After: I implemented untemper() and recovered the full 624-state from 624 consecutive outputs. The tempering function's invertibility is structural, not a bug. SHA-1's Merkle-Damgård construction has the same property — the hash output IS the internal state.
**Connection:** MT tempering invertibility ↔ SHA-1 output-as-state ↔ length extension attacks. Same structural flaw, different algorithms.

### DH MITM Is Trivial Without Authentication (Ch 34)
Before: I knew DH needed authentication. After: implementing the full MITM made it visceral. Replacing A_pub with p makes s=0 for both sides. The shared secret becomes SHA1(b'\x00')[:16] — a constant MITM knows. Echo bot fully compromised.
**Real-world mapping:** This is exactly why TLS uses certificates. DH alone = no authentication = MITM is trivial.

### SRP Zero-Key Bypass (Ch 37)
Before: I thought SRP was secure. After: A=0 makes S=0 for both sides regardless of password. Full auth bypass. This is devastating and almost every SRP implementation has had this bug. The fix (check A mod N ≠ 0) is trivially simple but easily missed.
**Surprise factor:** VERY HIGH. The attack is so simple it's almost embarrassing — send A=0, server computes S=0, you know the session key without the password.

### DSA Nonce Reuse Breaks Everything (Ch 44)
Before: I knew DSA required random k. After: Two signatures with same k → k recovered → private key recovered. This is how the PS3 was broken — Sony used a fixed k for all signatures. r = (g^k mod p) mod q is the same when k is the same. Two equations, one unknown (k), solve for k, then solve for x.
**Connection:** Same principle as SHA-1 length extension — a single piece of leaked information (repeated k / hash output as state) collapses the entire system.

### RSA Parity Oracle: 1 Bit × 1024 = Full Plaintext (Ch 46)
Before: I'd read about Bleichenbacher-style attacks but never implemented one. After: binary search via parity oracle. Multiply ciphertext by 2^e mod N, ask "is it even?" — each answer halves the search space. After 1024 iterations, full plaintext recovered (66/67 bytes correct, last byte off by 1 — rounding artifact).
**Insight:** This is the most beautiful attack in Cryptopals. A SINGLE BIT of oracle information, extracted ~log2(N) times, gives the complete plaintext. It's information-theoretically elegant: 1 bit × 1024 = 1024 bits of plaintext.

---

## Mistakes I Made

1. **SHA-1 padding in length extension:** Initial implementation didn't account for the message_length parameter correctly. The SHA-1 padding depends on the total length, including the unknown-key prefix. Had to iterate over possible key lengths and try each one. Eventually got it working by carefully constructing the glue padding for each key_len guess.

2. **MITM DH key derivation:** The shared secret s=0 has a subtlety — converting the integer 0 to bytes. Using `0.to_bytes(...)` gives b'' (empty), not b'\x00'. Both sides must use the same convention. Fixed by always using b'\x00' for s=0.

3. **SRP zero-key attack precision:** The simplified SRP (no k parameter) dictionary attack required careful alignment between the MITM's chosen B,g,u values and what the client computed with. Initial version used different values for the MITM and client, causing the HMAC comparison to fail. Fixed by having the MITM set its values and then having the client compute with exactly those values.

4. **RSA e=3 with small N:** First attempt with e=3 and small primes caused decryption to fail because m^3 didn't wrap the modulus for small messages (m^3 mod N ≠ m^3). This is actually the basis for Bleichenbacher's attack, but it meant my initial RSA test case (m=42 with 512-bit N) worked fine.

---

## Questions Still Open

1. **Formal security proofs:** I can state IND-CPA, IND-CCA, EUF-CMA definitions but haven't worked through actual security proofs (game-hopping, reduction to hard problems). Stanford CS255 weeks 7-12 cover this.

2. **Number field sieve:** Best known factoring algorithm for large integers. I know it's subexponential but haven't implemented it or worked through the algebraic number theory.

3. **Lattice-based crypto (Kyber, Dilithium):** Post-quantum candidates. I know the rough structure (MLWE, MSIS problems) but haven't implemented them.

4. **Elliptic curve cryptography:** Cryptopals Set 8 covers this. Haven't done it yet. Need to implement point addition, scalar multiplication, ECDSA.

5. **Cicada 3301:** The real puzzle. Requires all of the above plus steganography, number theory, and esoteric knowledge. The gate is cryptography mastery.

---

## Practice Parallels Table

| Cryptographic Concept | Practice Parallel |
|----------------------|-------------------|
| Padding oracle (1 bit → full plaintext) | Querent feedback ("yes/no") progressively reveals the full reading |
| Stream cipher nonce reuse | Reusing the same interpretive framework degenerates the reading |
| MT19937 state from 624 outputs | Enough readings from the same practitioner reveal their full framework |
| DH without authentication | The reading is vulnerable to the false-practitioner MITM |
| SRP zero-key bypass | Invalid input collapses authentication — guard the boundaries |
| DSA nonce reuse = PS3 break | Nonce (reading's unique ID) reuse = framework exposure |
| RSA parity oracle (1 bit × log N = full) | Binary feedback from querent progressively narrows to exact meaning |
| S-box nonlinearity | True insight is irreducible — not predictable from inputs alone |
| Key derivation (HKDF) | Transform shared insight into domain-specific actionable guidance |
| Authenticated encryption (AEAD) | A reading that cannot be manipulated without detection |

---

*— Dyrne, 2026-06-01. Sets 1-6 complete. Sets 7-8 (hashes + abstract algebra / ECC) remain.*
