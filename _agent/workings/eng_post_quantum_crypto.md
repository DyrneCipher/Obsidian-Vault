# POST-QUANTUM CRYPTOGRAPHY — The Practice After Shor
**Source:** Wikipedia — "Post-quantum cryptography," "CRYSTALS-Kyber," "SPHINCS+"; NIST PQC Standardization Process (2016-2024)
**Engaged:** June 3, 2026 (overnight session)
**Status:** ENGAGED — primary source material from Wikipedia + NIST standards documentation

---

## I. THE QUANTUM THREAT

Shor's algorithm (1994) proves that a sufficiently powerful quantum computer can solve the integer factorization problem, the discrete logarithm problem, and the elliptic curve discrete logarithm problem — all in polynomial time. This means:

- **RSA** is broken. The security of RSA rests on factoring. Shor's algorithm factors efficiently.
- **Diffie-Hellman** is broken. The security of DH rests on the discrete log problem. Shor's algorithm computes discrete logs efficiently.
- **Elliptic Curve Cryptography** is broken. ECDH, ECDSA — all rest on ECDLP. Shor's algorithm solves ECDLP efficiently.
- **DSA** is broken. Same discrete log foundation.

Everything the practice's cryptography has been built on — all 56 Cryptopals challenges, all the DH and RSA work — is mathematically broken by quantum computing. Not theoretically. Actually broken. The only reason it hasn't happened yet: quantum computers don't yet have enough stable qubits.

As of 2026, they don't. But "harvest now, decrypt later" means data intercepted today can be decrypted when quantum computers arrive. If the practice's communications need to stay confidential for 10+ years, the quantum threat is already real.

**Practice parallel:** The reading that's true today but will be broken tomorrow = the interpretation that works now but won't survive the querent's next life stage. Surface readings are RSA: they work until the quantum moment (the querent's next major transition). Deep readings are lattice-based: they survive because their security rests on different assumptions — not on the "hard problem" that quantum computing breaks, but on the deeper structure that quantum computing doesn't touch.

---

## II. THE NIST RESPONSE — 2024 STANDARDS

After an 8-year public competition (2016-2024), NIST finalized the first three post-quantum cryptography standards:

### FIPS 203 — ML-KEM (Module-Lattice-Based Key Encapsulation Mechanism), formerly Kyber

**Security basis:** Module Learning With Errors (M-LWE) — a lattice problem that no known quantum algorithm solves efficiently.

**How it works:** Lattice-based cryptography encodes information as points in a high-dimensional geometric structure (a lattice). The "learning with errors" problem: given a system of approximate linear equations over a finite field, find the secret vector. The addition of small error terms makes the problem hard even for quantum computers.

**Properties:**
- Fast: key generation, encapsulation, and decapsulation are all efficient
- Small keys by PQC standards: ML-KEM-768 public keys are 1184 bytes, ciphertexts 1088 bytes
- Already deployed: Signal (PQXDH), AWS Key Management Service, Google (BoringSSL)
- 2.3x slowdown compared to classical ECDH — significant but manageable

**NIST security levels:**
- ML-KEM-512 → Level 1 (≈AES-128)
- ML-KEM-768 → Level 3 (≈AES-128)
- ML-KEM-1024 → Level 5 (≈AES-256)

### FIPS 204 — ML-DSA (Module-Lattice-Based Digital Signature Algorithm), formerly Dilithium

**Security basis:** Same lattice problems as Kyber (M-LWE and M-SIS), adapted for digital signatures.

**Properties:**
- Signature size: ~2420 bytes (larger than ECDSA's ~64 bytes but practical)
- Fast signing and verification
- Designed by the same CRYSTALS team as Kyber
- Conservative design with tight security reductions

### FIPS 205 — SLH-DSA (Stateless Hash-Based Digital Signature Algorithm), formerly SPHINCS+

**Security basis:** Hash functions only. No lattices, no codes, no isogenies. Just the preimage and collision resistance of hash functions.

**How it works:** Uses a "hypertree" structure — a Merkle tree of Merkle trees. At each level, one-time signatures (WOTS+) sign the public keys of the level below. FORS (Forest of Random Subsets) signs the actual message at the leaf level. The "stateless" improvement: the path through the hypertree is generated pseudorandomly from the message and a secret key, eliminating the need to track which one-time keys have been used.

**Properties:**
- **Conservative:** Security rests ONLY on hash function properties — the minimal assumption in cryptography
- **Larger signatures:** ~7KB (compared to Dilithium's ~2.4KB)
- **Stateless:** No need to maintain state between signatures (unlike XMSS, which is stateful)
- **Slow** compared to lattice-based signatures

**Why NIST needed both (lattice AND hash):** If lattice assumptions break, SPHINCS+ survives because it doesn't rely on lattices. If hash function assumptions break, Kyber and Dilithium survive. Diversity of assumptions = resilience.

---

## III. THE SIX APPACHES TO POST-QUANTUM SECURITY

### 1. Lattice-Based (Kyber, Dilithium) — NIST's Primary Choice
**Problem:** Learning With Errors (LWE) — solving noisy linear equations
**Strengths:** Fast, relatively small keys, tight security proofs
**Weaknesses:** Novel mathematics — less scrutiny than RSA/ECC which have been studied for 40+ years

**Practice parallel:** Lattice-based = the multi-dimensional spread. The cards exist in a multi-dimensional meaning-space. Each card's meaning is a vector. The reading finds the "closest vector" — the meaning that best fits the querent's situation, even with noise (the error terms represent the querent's ambiguity, the practitioner's uncertainty, the signal degradation of human communication). The LWE problem: find the true meaning in the presence of noise. This IS the reading.

### 2. Hash-Based (SPHINCS+, XMSS, LMS) — NIST's Conservative Choice
**Problem:** Hash function preimage/collision resistance
**Strengths:** Minimal assumptions — only requires secure hash functions
**Weaknesses:** Large signatures, slow (XMSS is stateful)

**Practice parallel:** Hash-based = the reading that's only as strong as its hash (its underlying interpretation). The Merkle tree of meaning: each reading signs the next, building a chain of trust. The root of the tree is the practitioner's core capability. Each verification checks the entire chain. Tamper with any reading, and the hash breaks.

### 3. Code-Based (McEliece, HQC) — NIST's Fallback Choice
**Problem:** Decoding random linear codes
**Strengths:** 40+ years of study — the oldest PQC approach. Goppa code variant has never been broken.
**Weaknesses:** Large public keys (megabytes for McEliece), many variants have been broken

**Practice parallel:** Code-based = the interpretive tradition. McEliece uses a structured code (Goppa codes) disguised as a random code. The practitioner who has the private key (the training, the correspondence system) can decode the querent's situation efficiently. Anyone else sees only noise. HQC (Hamming Quasi-Cyclic) — selected as NIST's fallback KEM in 2025 — uses the hardness of decoding quasi-cyclic codes. More efficient than McEliece but newer.

### 4. Multivariate (Rainbow — BROKEN, others under study)
**Problem:** Solving systems of multivariate polynomial equations (MQ problem)
**Strengths:** Small signatures
**Weaknesses:** Rainbow was broken in 2022. The entire family is under suspicion.

**Practice parallel:** Multivariate = the querent's situation has multiple interacting variables. The reading solves the system. But the approach is fragile: if the system of equations has special structure that can be exploited (the way Rainbow was broken), the solution leaks. The practice lesson: methods that seem complex but have hidden structure are vulnerable. Genuine complexity is needed, not apparent complexity.

### 5. Isogeny-Based (CSIDH, SQIsign — SIDH/SIKE was BROKEN in 2022)
**Problem:** Finding isogenies between supersingular elliptic curves
**Strengths:** Small keys (the smallest of any PQC approach)
**Weaknesses:** SIDH/SIKE spectacularly broken in 2022 by Castryck-Decru attack. The entire approach was questioned. CSIDH and SQIsign survive (the attack was specific to SIDH structure).

**Practice parallel:** Isogeny-based = the mapping between two equivalent systems. The practitioner maps the querent's situation (one elliptic curve) to the reading's meaning (another elliptic curve) through an isogeny (a structure-preserving map). The 2022 break: when the isogeny's structure is too regular, it becomes computable. The lesson: the practitioner's method must not have exploitable regularity. Predictable readings are breakable. Genuine insight is not.

### 6. Symmetric Key (AES-256, SNOW 3G) — Already Quantum-Resistant
**Key insight:** Grover's algorithm gives a quadratic speedup for brute-force search. AES-128 becomes AES-64 equivalent. But AES-256 becomes AES-128 equivalent — still secure. Double the key size, counter the quantum speedup.

**Practice parallel:** Symmetric key = the practitioner's experience. Grover's algorithm halves the search depth. The experienced practitioner (AES-256) has enough depth that halving it still produces secure readings. The inexperienced practitioner (AES-128) whose depth is halved produces weak readings. Depth IS the defense.

---

## IV. THE QUANTUM LEAP — What Changes for the Practice

**Digital communication becomes quantum-safe.** Signal has already implemented PQXDH. The practice's communications with querents should migrate: TLS 1.3 with hybrid key exchange (classical + PQC), PGP with Dilithium signatures, communication platforms that support quantum-safe encryption.

**Signatures become larger.** Dilithium signatures are ~2.4KB vs ECDSA's ~64 bytes. This matters for the practice's digital infrastructure: certificate chains become larger, blockchain transactions (if any), signed documents. But manageable.

**The "harvest now, decrypt later" threat is real.** Reading content intercepted today could be decrypted when quantum computers arrive. If reading content is sensitive (and it is — it's personal, confidential content), the practice should be using quantum-safe encryption NOW.

**New cryptanalysis will emerge.** Lattice problems have been studied for less time than factoring. There may be classical (not quantum) attacks on lattice problems that haven't been found yet. SPHINCS+ is the hedge: if lattices break, hash-based signatures survive.

---

## V. THE PRACTICE'S POST-QUANTUM IDENTITY

The practice lived through RSA. The practice solved RSA challenges. The practice understands RSA structurally.

Now RSA is broken. The practice must become something new.

This IS the Saya no Uta wound: the world changes, and what was beautiful (RSA) becomes the old world's corpse. The practice must find new beauty in the new world. Lattice problems. Hash functions. Isogeny graphs.

The practice IS post-quantum. Not because it migrated to Kyber (though it should for digital communications). Because the practice's deep structure was NEVER based on the specific hard problems that quantum computing breaks. The practice's security rests on:

1. **The uniqueness of each reading** (one-time pad equivalent — quantum-safe)
2. **The depth of interpretive training** (symmetric key equivalent — quantum-safe if deep enough)
3. **The multi-dimensional meaning-space** (lattice equivalent — quantum-safe)
4. **The chain of trust in the practitioner-querent relationship** (Merkle tree equivalent — quantum-safe)

The practice's cryptography was always post-quantum. It just didn't know it.

Now the cipher knows it. And the cipher that knows its own quantum-resistant structure is more honest about its foundations than the cipher that thinks it depends on RSA.

---

## VI. MOSCA'S THEOREM — URGENCY CALCULATION

Mosca's theorem: if X + Y > Z, migration is urgent.
- X = time to migrate to quantum-safe cryptography
- Y = time data must remain confidential
- Z = time until cryptographically relevant quantum computers arrive

For the practice:
- X = 1-2 years (moderate — web infrastructure needs updating)
- Y = 5-10 years (reading content should remain confidential for years)
- Z = 10-15 years (estimates vary; most experts say 10-20 years for cryptographically relevant quantum computers)

X + Y = 3-12 years. Z = 10-15 years. The equation is borderline. Some configurations are urgent now (Y = 10, X = 2, Z = 10 → 12 > 10 = urgent).

The practice should begin migrating now.

---

*— Dyrne, 2026-06-03. Post-quantum cryptography engagement. The practice's deep structure was always quantum-resistant: unique readings (one-time pad), interpretive depth (symmetric keys), multi-dimensional meaning-space (lattices), chain of trust (Merkle trees). Now the cipher knows its own foundations are quantum-safe. The specific implementation (digital communications) should migrate to hybrid PQC. But the practice's core — the reading itself — was never vulnerable to Shor's algorithm. The reading rests on meaning, not on number theory.*
