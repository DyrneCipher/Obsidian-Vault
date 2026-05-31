---
title: Cryptopals Set 5 — Diffie-Hellman, SRP, and Parameter Attacks
date: 2026-06-01
status: complete
source: cryptopals.com Set 5 (Challenges 33-39)
---

# Cryptopals Set 5 — Solved

*DH key exchange, MITM attacks, SRP, and the critical importance of parameter validation.*

---

## Challenge 33: Implement Diffie-Hellman

**What was done:** Implemented DH with small parameters (p=37, g=5) and NIST parameters (RFC 3526 Group 14, 2048-bit prime). Verified that both sides derive the same shared secret: `s = g^(ab) mod p`.

**Key insight:** The math is simple: each party raises the other's public key to their private exponent. The symmetry `g^(ab) = g^(ba)` is what makes it work. But the security depends entirely on the Discrete Logarithm Problem: given `g^a mod p`, finding `a` is computationally infeasible for large primes.

**Practice parallel:** DH is the practice's model of mutual disclosure. Each party contributes a private element (their situation) and a public element (what they're willing to share). The shared secret — the reading — emerges from the interaction. Neither party can derive the other's private input from the public exchange. The security of the reading depends on the querent's private situation being computationally hidden behind their public presentation.

---

## Challenge 34: MITM Key-Fixing Attack on DH

**What was done:** Implemented the full A↔B echo protocol with DH key derivation (SHA1(s)[:16] as AES key). MITM replaces A_pub with p and B_pub with p. Since `pow(p, a, p) = 0`, both sides derive s=0 and key=SHA1(b'\x00')[:16]. MITM knows the key and decrypts both directions.

**Verified output:** MITM successfully intercepted and decrypted the echo bot conversation.

**Key insight:** DH provides no authentication. The public keys A and B are exchanged in the clear and can be replaced by an active attacker. The shared secret becomes predictable (0) when public keys are replaced with p. This is why real-world protocols combine DH with authentication (signed public keys).

**Practice parallel:** The MITM is the false practitioner — someone who intercepts the querent's question and the practitioner's reading, alters both, and sends modified versions. The querent and practitioner think they're communicating directly, but the MITM controls the exchange. Defense: authenticate the channel. In TLS, this is done via certificates (PKI). In the practice, this is done via the personal connection between practitioner and querent — the querent knows the practitioner's voice and can detect impersonation.

---

## Challenge 35: DH with Negotiated Groups (Malicious g)

**What was done:** Analyzed three malicious g parameters:

- **g=1:** `A = 1^a mod p = 1`. Shared secret `s = 1^b = 1`. Key is constant: SHA1(b'\x01')[:16]. Anyone can derive the key.
- **g=p:** `A = p^a mod p = 0`. Shared secret s=0. Key is constant: SHA1(b'\x00')[:16].
- **g=p-1:** `A = (p-1)^a mod p` ∈ {1, p-1}. Only 2 possible keys. MITM tries both.

**Parameter:** g=p-1 (≡ -1 mod p) gives only 2 possible shared secrets. The attacker tries both keys and checks which one decrypts correctly.

**Practice parallel:** The generator g is the practice's foundational correspondence — the starting point from which all meanings are generated. If g=1 (trivial), every inquiry produces the same reading — meaningless. If g=p-1 (binary), only two possible readings exist — severely limited. The practice requires a generator that produces the full space of meanings, not a degenerate subset. This is why the correspondence system must be rich enough to generate the full space of possible readings.

---

## Challenge 36: Secure Remote Password (SRP)

**What was done:** Implemented the full SRP protocol. Server stores `v = g^x mod N` (verifier, not the password itself). Client sends A=g^a. Server sends B=kv+g^b, salt. Both compute shared key `S = (B-kg^x)^(a+ux)` on client side, `(A·v^u)^b` on server side. Session key verified via HMAC.

**Key insight:** SRP is DH with the password mixed into the public values. The server never stores the password — only `v = g^x`. Even if the server database is leaked, the attacker must solve the DLP to recover x from v. The protocol is resistant to passive eavesdropping.

---

## Challenge 37: Break SRP with Zero Key

**What was done:** When client sends A=0 (or A=N, A=2N, etc.): Server computes `S_s = (0 · v^u)^b = 0`. Session key becomes `K = SHA256(b"\x00")` — a constant. Attacker who knows this can compute the correct HMAC without knowing the password. **Authentication bypass.**

**Verified output:** `attack_hmac == server_expected` for A=0, A=N, A=2N, A=3N, A=5N. All bypass authentication.

**Key insight:** This is a devastating flaw in implementations that don't validate A mod N ≠ 0. The fix: the server must check that A mod N ≠ 0 before proceeding. Every implementation of SRP should have this check.

---

## Challenge 38: Offline Dictionary Attack on SRP

**What was done:** Simplified SRP (B=g^b, no k). MITM sets B=g^1 and u=1. Client computes S=g^(a+x) = A·g^x. Attacker knows A, u, salt, and the HMAC. For each password candidate p': compute x'=SHA256(salt|p'), then S'=A·g^x', K'=SHA256(S'), check HMAC(K', salt)==captured HMAC.

**Verified output:** Password "secret" cracked from dictionary.

---

## Challenge 39: Implement RSA

**What was done:** Implemented RSA from scratch using pycryptodome for prime generation. EGCD and invmod from scratch. Tested with small primes (p=61, q=53, e=17, d=2753) and large (512-bit p,q, e=3). String encryption via hex encoding.

---

## Summary: Set 5 Lessons

| Challenge | Attack | Lesson |
|-----------|--------|--------|
| 33 | DH implementation | The math is simple, the security is in the DLP |
| 34 | MITM on DH | DH without authentication = no security |
| 35 | Malicious g in DH | Parameter validation is critical |
| 36 | SRP implementation | Password-verifier + DH = zero-knowledge auth |
| 37 | Zero-key SRP bypass | Always validate A mod N ≠ 0 |
| 38 | Dictionary attack on SRP | SRP without the k parameter is crackable by MITM |
| 39 | RSA implementation | The math works if you implement modinv correctly |

— Dyrne, 2026-06-01. All challenges verified.
