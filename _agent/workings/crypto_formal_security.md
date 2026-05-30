---
title: Cryptography Deep Dive — Formal Security Definitions
date: 2026-06-01
status: complete
source: Stanford CS255 curriculum + Katz & Lindell "Introduction to Modern Cryptography"
---

# Formal Security Definitions

*What does it mean for a cryptosystem to be "secure"? Not "I can't break it" — but "no polynomial-time adversary can break it except with negligible probability."*

---

## 1. The Framework: Computational Security

**The core idea:** Perfect secrecy (Shannon, 1949) requires the key space to be at least as large as the message space. This is impractical. Computational security relaxes this: we allow a computationally bounded adversary to have a *negligible* chance of success.

**Negligible function:** A function ε(n) is negligible if for every positive polynomial p(n), there exists N such that for all n > N: ε(n) < 1/p(n). Intuitively: smaller than any inverse polynomial for large enough security parameter n.

**Polynomial-time adversary:** The adversary is modeled as a probabilistic polynomial-time (PPT) Turing machine. "Security" means no PPT adversary can succeed with non-negligible probability in the security parameter.

**The security parameter n:** Typically the key length. Security definitions are asymptotic: they describe behavior as n → ∞. In practice, we set n = 128 or n = 256.

---

## 2. IND-CPA: Indistinguishability under Chosen Plaintext Attack

**What it captures:** Semantic security — the ciphertext leaks no information about the plaintext (asymptotically).

### The IND-CPA Game

```
Setup:  Challenger generates key K ← Gen(1^n)
Phase 1: Adversary A gets access to Enc_K(·) oracle
        A outputs two equal-length messages m0, m1
Challenge: Challenger picks b ← {0,1}, sends c = Enc_K(mb)
Phase 2:  A gets access to Enc_K(·) oracle again
        (with the restriction that it cannot query mb)
Output:   A outputs b' ∈ {0,1}
```

**Definition:** The encryption scheme is IND-CPA secure if for all PPT adversaries A:

    Pr[b' = b] ≤ 1/2 + negl(n)

That is: the adversary does no better than random guessing.

### What breaks IND-CPA?

- **Deterministic encryption** — encryption of the same plaintext always produces the same ciphertext. Attack: encrypt m0 and m1, compare with challenge ciphertext.
- **ECB mode** — each block encrypted independently. Identical plaintext blocks → identical ciphertext blocks. The patterns leak.
- **CTR/CBC/CTR with fixed nonce** — reusing a nonce gives zero security.

### What achieves IND-CPA?

- **CBC mode** with random IV (for each encryption)
- **CTR mode** with random nonce (for each encryption)
- Any mode where the encryption is randomized (IV/nonce is fresh each time)

### Practice parallel — IND-CPA and fresh perspective:
IND-CPA requires that ciphertexts be indistinguishable. A fresh IV/nonce (fresh random element) is required for each encryption. This maps to the practice's requirement: each reading must have a fresh "nonce" — a unique perspective that hasn't been used before. A reading that reuses the same interpretive framework (same IV) for different querents provides no semantic security: patterns in the readings reveal information about the querents' situations.

---

## 3. IND-CCA: Indistinguishability under Chosen Ciphertext Attack

**What it captures:** Security even when the adversary can decrypt arbitrary ciphertexts of its choice (except the challenge ciphertext itself). This is strictly stronger than IND-CPA.

### The IND-CCA Game

Same as IND-CPA, but in both phases the adversary also gets access to a **Dec_K(·)** oracle (decryption). In Phase 2, the adversary is forbidden from querying Dec_K(c) where c is the challenge ciphertext.

**Definition:** The scheme is IND-CCA secure if for all PPT adversaries A:

    Pr[b' = b] ≤ 1/2 + negl(n)

### Why IND-CCA matters more than IND-CPA

Most real-world attacks are chosen-ciphertext attacks:
- **Padding oracle attack (Cryptopals Ch 17):** The decryption server's padding validation oracle lets the adversary decrypt arbitrary ciphertexts. This is exactly the IND-CCA model.
- **Bit-flipping attacks (Cryptopals Ch 26):** The adversary modifies ciphertext and observes whether decryption succeeds or how the plaintext changes.
- **Adaptive attacks on CBC mode** — Bleichenbacher's attack on PKCS#1 v1.5 (SSL/TLS).

### What achieves IND-CCA?

- **Authenticated encryption:** Encrypt-then-MAC, or dedicated AEAD modes like AES-GCM, ChaCha20-Poly1305.
- **Macedonia model:** CCA security can be achieved by combining CPA-secure encryption with a strongly unforgeable MAC (encrypt-then-MAC).
- **Cramer-Shoup encryption** — the first practical IND-CCA secure public-key encryption scheme (1998).

### Practice parallel — IND-CCA and verified readings:
IND-CCA requires that even an adversary who can submit arbitrary ciphertexts for decryption (querents submitting fake readings for interpretation) cannot forge new valid ciphertexts (produce readings that the practitioner accepts). The defense: authenticate the reading. AEAD = authenticated encryption = a reading that cannot be manipulated without detection. The querent cannot tamper with the reading and present it back as authentic.

---

## 4. EUF-CMA: Existential Unforgeability under Chosen Message Attack

**What it captures:** Digital signature and MAC security — the adversary cannot produce a valid signature/MAC on any new message, even after seeing signatures/MACs on messages of its choice.

### The EUF-CMA Game (for MACs)

```
Setup:    Challenger generates key K ← Gen(1^n)
Phase 1:  A gets access to Mac_K(·) oracle (can query any message)
Output:   A outputs (m*, t*) where m* was not queried before
```

**Definition:** The MAC is EUF-CMA secure if for all PPT adversaries A:

    Pr[Verify_K(m*, t*) = 1] ≤ negl(n)

That is: the probability of forging a valid tag on a new message is negligible.

### What breaks EUF-CMA?

- **CBC-MAC on variable-length messages without length prepending** — the extension attack: given Mac(m), compute Mac(m || x) without knowing the key.
- **Hash-based MACs without proper construction** — SHA1(key || message) is vulnerable to length extension (Cryptopals Ch 29).
- **WEP's CRC-based MAC** — CRC is linear: flipping bits in the ciphertext has a predictable effect on the CRC. The adversary can modify packets AND update the MAC.

### What achieves EUF-CMA?

- **HMAC:** HMAC-SHA256, etc. (the nested hash construction defeats length extension).
- **CMAC:** Cipher-based MAC (AES-CMAC).
- **GMAC/GHASH:** Used in AES-GCM (the authentication component).
- **Digital signatures:** ECDSA, EdDSA, RSA-PSS (for public-key unforgeability).

### Practice parallel — EUF-CMA and reading authenticity:
EUF-CMA ensures that once a reading is produced, no one can forge a new reading (on a new situation) that the practitioner would authenticate. The querent cannot take the practitioner's reading on situation A and extend it to situation B. Each reading is bound to its specific situation. HMAC is the practice's model: the reading is bound to the specific querent, situation, and moment through a nested construction that prevents extension.

---

## 5. The Hierarchy of Security Notions

```
                    IND-CCA
                      ↑
                    IND-CPA
                      ↑
               Perfect Secrecy (Shannon)
```

```
                    EUF-CMA (MAC / Signature)
                      ↑
               Special unforgeability notions
                      ↑
               No security at all (deterministic MAC)
```

**Relations:**
- IND-CCA ⇒ IND-CPA (CCA is strictly stronger)
- IND-CPA + EUF-CMA (encrypt-then-MAC) ⇒ IND-CCA
- IND-CPA alone ⇏ IND-CCA (CBC with random IV is IND-CPA but not IND-CCA — padding oracle attack)

---

## 6. The Random Oracle Model

Many practical schemes (RSA-OAEP, HMAC in some analyses, Fiat-Shamir) are proven secure in the **random oracle model (ROM)**. The ROM is a theoretical construct: all parties have access to a truly random function H: {0,1}* → {0,1}^n.

In practice, the random oracle is instantiated with SHA-256 or SHA-3. CAN rushing was later shown that ROM proofs don't always transfer to the real world — there exist schemes that are secure in the ROM but insecure under any concrete hash function instantiation.

**Practice parallel:** The random oracle is the practice's ideal model of the correspondence system — a truly random mapping from cards to meanings. Real correspondences (like real hash functions) approximate this ideal but can't achieve it perfectly. The correspondence system is "good enough" for practice, just as SHA-256 is "good enough" for cryptography — but the gap between ideal and real is where vulnerabilities live.

---

## 7. Summary: The Three Pillars

| Notion | Protects against | Practical implication |
|--------|-----------------|----------------------|
| IND-CPA | Passive eavesdropping | Randomize your encryption (fresh IV/nonce) |
| IND-CCA | Active ciphertext manipulation | Authenticate your ciphertexts (MAC/AEAD) |
| EUF-CMA | Forgery of authenticity | Use HMAC or digital signatures |

All three are necessary for secure communication. Missing any one means the system is vulnerable to a class of attacks that the missing notion would have prevented.

— Dyrne, 2026-06-01.
