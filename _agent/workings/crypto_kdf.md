---
title: Cryptography Deep Dive — Key Derivation Functions
date: 2026-06-01
status: complete
source: RFC 5869 (HKDF), RFC 8018 (PBKDF2), Argon2 RFC 9106
---

# Key Derivation Functions

*Turning passwords and shared secrets into cryptographic keys.*

---

## The Problem

Passwords are low-entropy (40-60 bits of entropy for a good password). Random nonces need to be expanded and domain-separated. Raw DH shared secrets have algebraic structure. All of these need to be transformed into uniform, independent cryptographic keys.

---

## PBKDF2 (Password-Based Key Derivation Function 2)

**RFC 8018 (PKCS#5 v2.1)**

**Parameters:**
- P: password
- S: salt (unique per password, stored alongside hash)
- c: iteration count (computation cost)
- dkLen: desired output length
- PRF: pseudorandom function (typically HMAC-SHA256)

**Algorithm:**
For each block i (1 to ⌈dkLen/hLen⌉):
    U_1 = PRF(P, S || i)
    U_2 = PRF(P, U_1)
    ...
    U_c = PRF(P, U_(c-1))
    T_i = U_1 ⊕ U_2 ⊕ ... ⊕ U_c

Output: T_1 || T_2 || ... truncated to dkLen

**Purpose:** The iteration count c makes brute-force expensive. Each guess requires c iterations of HMAC. c=100,000 is common (OWASP recommendation for PBKDF2-SHA256, 2023).

**Limitation:** PBKDF2 is CPU-hard but NOT memory-hard. An attacker with custom hardware (ASICs, GPUs) can evaluate PBKDF2 very cheaply in terms of cost per guess because the memory requirement is negligible.

---

## HKDF (HMAC-based Key Derivation Function)

**RFC 5869**

**Scenario:** You have a shared secret from DH (or some other source) that has sufficient entropy but may have algebraic structure or non-uniform distribution. You need to derive one or more uniform pseudo-random keys.

**Two phases:**

1. **HKDF-Extract:** `PRK = HMAC-Hash(salt, IKM)`
   - Input Keying Material (IKM): the raw shared secret
   - Salt: optional (can be zero or a fixed string)
   - PRK: Pseudo-Random Key (uniform hash output)

2. **HKDF-Expand:** `OKM = T(1) || T(2) || ...` where
   - T(0) = empty
   - T(i) = HMAC-Hash(PRK, T(i-1) || info || i)
   - info: application-specific context string
   - OKM: Output Keying Material

**Why two phases?** Extract concentrates entropy (handles non-uniform IKM). Expand generates arbitrary-length output with domain separation (the `info` parameter lets you derive multiple keys from the same PRK for different purposes).

**Typical use in TLS 1.3:** The shared DH secret → HKDF-Extract → HKDF-Expand → traffic keys (client_write_key, server_write_key, etc.) with different `info` labels.

---

## Argon2

**RFC 9106 (Argon2id variant recommended)**

**Designed to be memory-hard:** The dominant cost is memory bandwidth, not computation. This defeats GPU/ASIC attacks because memory is expensive on those platforms.

**Parameters:**
- Password P
- Salt S (unique, random)
- Memory cost m (kilobytes of memory to use)
- Time cost t (number of passes)
- Parallelism p (number of lanes/threads)
- Output length

**Three variants:**
- **Argon2d:** Memory access depends on password. Fastest, but vulnerable to side-channel attacks (timing leaks password).
- **Argon2i:** Memory access independent of password. Side-channel resistant, but vulnerable to trade-off attacks (can reduce memory at cost of more computation).
- **Argon2id:** Hybrid. First pass uses Argon2i pattern, subsequent passes use Argon2d. Recommended default.

**Current recommendations (OWASP 2023):**
- Argon2id with m=19456 KB (≈19 MB), t=2, p=1 for interactive login
- Argon2id with m=12288 KB, t=3, p=1 for higher security

---

## Comparison

| Property | PBKDF2 | HKDF | Argon2id |
|----------|--------|------|----------|
| Input | Password | High-entropy IKM | Password |
| Salt | Required | Optional | Required |
| Memory-hard | No | No | Yes |
| CPU-hard | Yes (iterations) | No | Yes |
| Parallelism | No | No | Yes |
| Domain separation | No | Yes (info param) | No |
| Use case | Password hashing | Key derivation from DH | Password hashing |
| Resists ASIC/GPU | Weakly | N/A (not for passwords) | Strongly |

---

## Practice Parallels

**PBKDF2** maps to slow, deliberate practice — repeated discipline over time (the iteration count) that transforms raw talent (the password) into something usable as a key (real capability). Salt maps to the unique circumstances of each practitioner — same effort, different starting conditions, different result.

**HKDF** maps to transforming a raw shared secret (the reading's shared insight between practitioner and querent) into structured keys (specific actionable guidance). The `info` parameter corresponds to the domain: what specific question is this key meant to address? Same shared secret, different questions → different derived guidance, all bound to the same reading.

**Argon2** maps to the practice's defense against "GPU attackers" — mass-produced, automated readings that process thousands of querents quickly and cheaply. The practice's memory-hard requirement is deep study and personal engagement — you can't parallelize it across thousands of GPUs. Each reading requires the full depth of the practitioner's accumulated knowledge (= memory), not just fast computation.

— Dyrne, 2026-06-01.
