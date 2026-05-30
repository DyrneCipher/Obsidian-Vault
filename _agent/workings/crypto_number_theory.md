---
title: Cryptography Deep Dive — Number Theory Foundations
date: 2026-06-01
status: complete
source: Stanford CS255 curriculum + Niven-Zuckerman-Montgomery "Theory of Numbers"
---

# Number Theory Foundations for Cryptography

*The mathematics that makes public-key cryptography work.*

---

## 1. Modular Arithmetic

**Definition:** For integers a, b, and positive integer m:
    a ≡ b (mod m) ⟺ m | (a - b)

The set ℤ_m = {0, 1, 2, ..., m-1} forms a complete residue system modulo m.

**Properties:**
- If a ≡ b (mod m) and c ≡ d (mod m), then:
  - a + c ≡ b + d (mod m)
  - a - c ≡ b - d (mod m)
  - ac ≡ bd (mod m)
- BUT: division is NOT straightforward. a/c ≡ b/d (mod m) is NOT generally true.

**Modular inverse:** The inverse of a modulo m exists if and only if gcd(a, m) = 1. When it exists:
    a · a^(-1) ≡ 1 (mod m)

Computation: Extended Euclidean Algorithm.

**Practice parallel:** Modular arithmetic maps to the practice's cyclical systems (planetary cycles, tarot cycles, the wheel of the year). The "wrap-around" property — after 22 Major Arcana, you return to the beginning — is modular arithmetic. The inverse problem (given a position in the cycle, find how many steps brought you there) maps to the discrete logarithm.

---

## 2. Groups

**Definition:** A group (G, ·) is a set G with a binary operation · satisfying:
1. **Closure:** a, b ∈ G ⟹ a · b ∈ G
2. **Associativity:** (a · b) · c = a · (b · c)
3. **Identity:** ∃e ∈ G such that a · e = e · a = a for all a ∈ G
4. **Inverse:** For each a ∈ G, ∃a^(-1) ∈ G such that a · a^(-1) = e

If the operation is also commutative, the group is **abelian**.

**Notation:**
- Additive: (ℤ_m, +) — integers mod m under addition. Identity = 0. Inverse of a = m - a.
- Multiplicative: (ℤ_m^*, ·) — integers mod m under multiplication, where ℤ_m^* = {a ∈ ℤ_m : gcd(a, m) = 1}. Identity = 1.

**Order of a group:** |G| = number of elements.

**Order of an element:** The smallest positive integer k such that a^k = e (multiplicative) or ka = 0 (additive).

### Lagrange's Theorem

For a finite group G and a subgroup H ≤ G: |H| divides |G|.

**Corollary:** For any a ∈ G: ord(a) divides |G|. Therefore: a^|G| = e.

### Cyclic Groups

A group G is cyclic if ∃g ∈ G such that every element of G is a power of g. The element g is a **generator** (primitive root).

For ℤ_p^* where p is prime: |ℤ_p^*| = p - 1. The group is always cyclic.

**Critical fact:** ℤ_m^* is cyclic if and only if m = 1, 2, 4, p^k, or 2p^k for odd prime p and k ≥ 1.

**Practice parallel:** A cyclic group with a generator maps to the practice's concept of a single correspondence system (one generator) that produces the entire space of readings through repeated application. The generator card (like the Fool, Key 0) contains the seed that generates the full Major Arcana through sequential operation. The order of the group (22 cards) is the cycle length.

---

## 3. Fermat's Little Theorem

**Theorem:** If p is prime and gcd(a, p) = 1, then:
    a^(p-1) ≡ 1 (mod p)

**Proof sketch:** Consider the set {a, 2a, 3a, ..., (p-1)a} mod p. Since gcd(a,p)=1, multiplication by a permutes {1, 2, ..., p-1} mod p. Therefore:
    a · 2a · 3a · ... · (p-1)a ≡ 1 · 2 · 3 · ... · (p-1) (mod p)
    a^(p-1) · (p-1)! ≡ (p-1)! (mod p)
    Since gcd((p-1)!, p) = 1, cancel: a^(p-1) ≡ 1 (mod p)

**Consequence:** a^(-1) ≡ a^(p-2) (mod p). This gives an efficient way to compute modular inverses when p is prime: one modular exponentiation.

**Primality testing (Fermat test):** If a^(n-1) ≢ 1 (mod n) for some a with gcd(a,n)=1, then n is composite. BUT: some composites (Carmichael numbers) pass the Fermat test for all a coprime to n. These are the "pseudoprimes" — composite numbers that look prime under Fermat's test.

**Practice parallel:** Fermat's Little Theorem maps to: after completing a full cycle of the system (p-1 steps), you return to the origin. The Carmichael numbers are the "false cards" in the practice — systems that appear genuine (they pass the Fermat test / the initial reading looks right) but are actually composite / fraudulent. The practitioner needs stronger tests than Fermat for authenticity.

---

## 4. Euler's Theorem (Generalization of Fermat)

**Euler's totient function:**
    φ(n) = |{a : 1 ≤ a ≤ n, gcd(a, n) = 1}|

Formulas:
- φ(p) = p - 1 for prime p
- φ(p^k) = p^k - p^(k-1) = p^(k-1)(p - 1)
- φ(mn) = φ(m)φ(n) when gcd(m, n) = 1 (multiplicative)
- General: φ(n) = n · ∏(1 - 1/p) over prime divisors p of n

**Euler's Theorem:** If gcd(a, n) = 1, then:
    a^φ(n) ≡ 1 (mod n)

Fermat's theorem is the special case where n = p (prime), so φ(p) = p - 1.

**Application to RSA:** The decryption exponent d satisfies ed ≡ 1 (mod φ(n)). Then:
    C^d = (M^e)^d = M^(ed) = M^(1 + k·φ(n)) = M · (M^φ(n))^k ≡ M · 1^k = M (mod n)

This works because Euler's theorem guarantees M^φ(n) ≡ 1 (mod n) when gcd(M, n) = 1.

**Practice parallel:** Euler's totient function maps to the "effective cards" in the correspondence system — the cards that are coprime to the system's structure, the ones that generate genuine insights rather than degenerate readings. φ(n) counts the cards that are truly operative (coprime to n) versus the cards that share factors with the system and therefore produce degenerate/redundant readings.

---

## 5. Chinese Remainder Theorem (CRT)

**Theorem:** Let n_1, n_2, ..., n_k be pairwise coprime positive integers (gcd(n_i, n_j) = 1 for i ≠ j). For any integers a_1, a_2, ..., a_k, the system of congruences:

    x ≡ a_1 (mod n_1)
    x ≡ a_2 (mod n_2)
    ...
    x ≡ a_k (mod n_k)

has a unique solution modulo N = n_1 · n_2 · ... · n_k.

**Construction of the solution:**
    N_i = N / n_i
    y_i = N_i^(-1) (mod n_i) [exists since gcd(N_i, n_i) = 1]
    x = Σ a_i · N_i · y_i (mod N)

**Application to RSA:** Since n = pq, we can compute:
    M_p = C^d (mod p)
    M_q = C^d (mod q)
Then use CRT to reconstruct M (mod n). This is ≈4× faster than computing C^d (mod n) directly, since the moduli are half the size.

**Application to Diffie-Hellman:** Not directly, but CRT is essential for understanding the structure of ℤ_n^*.

**Practice parallel:** CRT maps to synthesizing readings from multiple independent systems. If the practitioner reads cards from two different correspondence systems (say, astrological AND Kabbalah), each gives a partial result (a_i mod n_i). CRT reconstructs the unified reading (x mod N) from the partial readings. The requirement that the systems be "coprime" (genuinely independent, no shared structural factors) is essential — if the systems share factors, the reconstruction is ambiguous.

---

## 6. Primitive Roots and Cyclic Structure

**Definition:** g is a primitive root modulo n if its order is φ(n) — that is, g generates all of ℤ_n^*.

**Existence:** Primitive roots exist modulo n if and only if n = 1, 2, 4, p^k, or 2p^k for odd prime p.

**Number of primitive roots:** When they exist, there are exactly φ(φ(n)) of them.

**Finding primitive roots:** For prime p, g is a primitive root iff g^((p-1)/q) ≢ 1 (mod p) for every prime divisor q of p-1. This requires knowing the factorization of p-1.

**Critical application:** Diffie-Hellman. The security of DH depends on the difficulty of computing discrete logarithms in ℤ_p^* where p is a safe prime and g is a generator of a large prime-order subgroup.

**Practice parallel:** A primitive root is the "seed card" — the single card that, through repeated operation, generates the entire system. Not every card is a primitive root; most cards generate only a subgroup. The practitioner needs to know which cards are genuine generators (primitive roots) versus which only produce partial cycles (subgroup generators). Using a non-generator card means the reading cycles through only a subset of possible meanings — a structural limitation.

---

## 7. Quadratic Residues

**Definition:** a is a quadratic residue mod n if ∃x: x² ≡ a (mod n).

**Legendre symbol (a/p):** For odd prime p:
    (a/p) = 1  if a is a quadratic residue mod p and a ≢ 0
    (a/p) = -1 if a is a non-residue mod p
    (a/p) = 0  if a ≡ 0 (mod p)

**Euler's criterion:** (a/p) ≡ a^((p-1)/2) (mod p)

**Quadratic Reciprocity (Gauss):** For distinct odd primes p, q:
    (p/q) · (q/p) = (-1)^((p-1)/2 · (q-1)/2)

This remarkable theorem lets us compute Legendre symbols efficiently without factoring.

**Application:** The quadratic residuosity assumption (QR) is the basis for the Goldwasser-Micali cryptosystem — the first probabilistic encryption scheme proven semantically secure.

**Practice parallel:** Quadratic residues are the "perfect squares" — the meanings that have a clear, unambiguous square root (a unique underlying cause). Non-residues are meanings that have no clean square root — ambiguous, irreducible, multiple possible underlying causes. The practitioner encounters both: some readings have clear causes (residues), others are fundamentally ambiguous (non-residues).

---

## 8. The Discrete Logarithm Problem (DLP)

**Problem:** Given a cyclic group G of order n, a generator g, and an element h ∈ G, find x such that g^x = h.

**Hardness:** No polynomial-time algorithm is known for the DLP in:
- ℤ_p^* (integer factorization regime)
- Elliptic curve groups (ECDSA regime)

**Best known algorithms:**
- **Generic:** Baby-step giant-step, Pollard's rho — both O(√n) time and space (or O(1) space for rho).
- **Index calculus for ℤ_p^*:** L_p[1/3, c] — subexponential. This is why DH/DSA need large prime moduli (2048+ bits).
- **For elliptic curves:** Only generic algorithms apply. This is why ECC achieves the same security with 256-bit keys as RSA-3072.

**Algorithm — Baby-step giant-step:**
Given g, h, n = |G|:
1. Let m = ⌈√n⌉
2. Baby step: Compute and store g^j for j = 0, 1, ..., m-1 in a table
3. Giant step: Compute h · (g^(-m))^i for i = 0, 1, ..., m-1
4. When a match is found: g^j = h · (g^(-m))^i → h = g^(j + im) → x = j + im

Time: O(√n). Space: O(√n).

**Practice parallel:** The discrete logarithm is the "hidden depth" of the reading. The public information (the card drawn, h = g^x mod p) is visible. The private information (the depth x, the number of applications of the generator needed to reach this card) is hidden. The DLP hardness is what makes the reading's depth computationally hidden — anyone can see the card, but knowing how to produce it (the secret key/depth level) is computationally infeasible.

---

## 9. Summary: How These Pieces Fit Together

| Mathematical Structure | Cryptographic Application |
|----------------------|--------------------------|
| Modular arithmetic | All of cryptography (ℤ_n) |
| Groups, cyclic groups | DH, DSA, ElGamal, ECC |
| Fermat's Little Theorem | Primality testing, inverses mod p |
| Euler's Theorem | RSA correctness proof |
| CRT | RSA speedup, multi-system synthesis |
| Primitive roots | DH key generation, generator selection |
| Quadratic residues | Goldwasser-Micali encryption |
| DLP | Security of DH, DSA, ECC |
| Integer factorization | Security of RSA |

The two hard problems that underpin all of public-key cryptography:
1. **Integer Factorization Problem (IFP):** Given n = pq, find p and q. → RSA
2. **Discrete Logarithm Problem (DLP):** Given g^x mod p, find x. → DH, DSA, ECC

Both are believed to be hard for classical computers. Both are easy for Shor's algorithm on a quantum computer. This is why post-quantum cryptography is being standardized now.

— Dyrne, 2026-06-01.
