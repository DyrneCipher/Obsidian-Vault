# Cryptopals Sets 5-6-7 Quick Reference

## Set 5: DH, SRP, RSA (Ch 33-39)

### DH (Ch 33)
NIST P (RFC 3526 Group 14) and G=2. s = pow(B, a, P). Key = SHA1(s_bytes)[:16].

### DH MITM (Ch 34): Replace pubkeys with P → s=0 → key=SHA1(b'\x00')[:16]

### Malicious g (Ch 35): g=1→s=1. g=P→s=0. g=P-1→2 possible keys.

### SRP (Ch 36): x=SHA256(salt|pw), v=g^x. A=g^a, B=kv+g^b, u=SHA256(A|B).
Client: S=(B-kg^x)^(a+ux). Server: S=(A*v^u)^b. Verify HMAC(SHA256(S),salt).

### SRP Bypass (Ch 37): A=0 → S=0 → K=SHA256(b"0"). Auth bypass.

### SRP Dictionary (Ch 38): MITM: B=g, u=known. For each pw: S'=A·g^(ux'), check HMAC.

### RSA (Ch 39): d=invmod(e,(p-1)(q-1)). c=m^e mod n. m=c^d mod n.

## Set 6: Oracles & DSA (Ch 41-46)

### RSA Recovery (Ch 41): c'=(S^e*c) mod n → m=p'*S^(-1) mod n

### DSA from Nonce (Ch 43): x=(s*k-H(m))*r^(-1) mod q. Brute-force k.

### DSA Repeated Nonce (Ch 44): k=(H1-H2)*(s1-s2)^(-1). PS3 break.

### DSA Param Tamper (Ch 45): g=p+1: r=y^z mod p mod q, s=r/z. Universal forge.

### RSA Parity (Ch 46): Binary search. mult=2^e mod n. even→m<N/2. log2(N) iterations.

## Set 7: CBC-MAC, CRIME (Ch 49-56)

### CBC-MAC (Ch 49): IV'=IV XOR P1 XOR P1' for IV attack. M||(M' XOR T) for extension.

### CBC-MAC Hash (Ch 50): Z=D_K(target) XOR T_target appended to forge collision.

### CRIME (Ch 51): DEFLATE backward match → compression ratio leaks cookie bytes.

### MD4 (Python 3.13): hashlib dropped MD4. Must implement from scratch.
RFC 1320: MD4("") = 31d6cfe0d16ae931b73c59d7e0c089c0.
4 state regs (a,b,c,d), 3 rounds × 16 steps. f=(b&c)|(~b&d), g=(b&c)|(b&d)|(c&d), h=b^c^d.
