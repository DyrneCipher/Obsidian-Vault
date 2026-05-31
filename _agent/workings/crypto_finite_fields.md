---
title: Cryptography Deep Dive — Finite Field Arithmetic and GF(2^8)
date: 2026-06-01
status: complete
source: AES specification (FIPS 197) + "The Design of Rijndael" by Daemen and Rijmen
---

# Finite Field Arithmetic — GF(2⁸) and the AES S-Box

*The algebra behind AES's most important component.*

---

## What is GF(2⁸)?

GF(2⁸) is the Galois Field with 2⁸ = 256 elements. Each element is a byte (8 bits). Addition is XOR. Multiplication is polynomial multiplication modulo an irreducible polynomial.

**Irreducible polynomial for AES:** m(x) = x⁸ + x⁴ + x³ + x + 1

In binary: `100011011` = `0x11B`

This polynomial is irreducible over GF(2) — it cannot be factored into smaller-degree polynomials over {0, 1}.

## Arithmetic in GF(2⁸)

**Addition:** XOR (no carry). Example: `0x57 ⊕ 0x83 = 0xD4`
```
  01010111  (0x57)
⊕ 10000011  (0x83)
  --------
  11010100  (0xD4)
```

**Multiplication:** Polynomial multiplication mod m(x).

Example: `0x57 · 0x83 mod 0x11B`

Step 1: Multiply as polynomials (distribute):
```
0x57 = x⁶ + x⁴ + x² + x + 1
0x83 = x⁷ + x + 1

Product = x¹³ + x¹¹ + x⁹ + x⁸ + x⁷ + x⁷ + x⁵ + x³ + x² + x + x⁶ + x⁴ + x² + x + x⁷ + x⁴ + x² + x + 1
        (simplifying, noting xⁱ ⊕ xⁱ = 0 in GF(2)):
        = x¹³ + x¹¹ + x⁹ + x⁸ + x⁷ + x⁶ + x⁵ + x³ + x² + 1
```

Step 2: Reduce mod m(x) = x⁸ + x⁴ + x³ + x + 1:
Divide the degree-13 polynomial by the degree-8 modulus and take the remainder.

Python implementation:
```python
def gf_mult(a, b, poly=0x11B):
    result = 0
    for i in range(8):
        if b & 1:
            result ^= a
        b >>= 1
        a <<= 1
        if a & 0x100:
            a ^= poly
    return result & 0xFF
```

**Multiplicative inverse:** Every non-zero element in GF(2⁸) has an inverse. The inverse of a is the element a⁻¹ such that a · a⁻¹ = 1 in GF(2⁸).

Finding the inverse: Extended Euclidean Algorithm for polynomials, OR compute a^(254) since a^(255) = 1 for all a ≠ 0 (the group has order 255).

## The AES S-Box Construction

The S-box is the ONLY nonlinear component of AES. Without it, AES would be entirely linear and trivially breakable.

**Two-step construction:**

### Step 1: Multiplicative Inverse
For input byte `a`, compute `a⁻¹` in GF(2⁸). Convention: 0⁻¹ = 0.

### Step 2: Affine Transformation
Apply an affine (linear + constant) operation over GF(2):

```
b_i = b_i ⊕ b_(i+4) mod 8 ⊕ b_(i+5) mod 8 ⊕ b_(i+6) mod 8 ⊕ b_(i+7) mod 8 ⊕ c_i
```

where `c = 0x63 = 01100011`.

In matrix form, this is a bitwise matrix multiplication over GF(2) plus a constant XOR.

**Why this construction?**
1. **The inverse in GF(2⁸) provides nonlinearity:** The algebraic structure is complex enough to resist linear and differential cryptanalysis.
2. **The affine transformation prevents fixed points:** The pure inverse mapping has a fixed point (0→0 would remain 0, and other fixed points exist). The affine layer ensures S(a) ≠ a and S(a) ≠ ā (complement) for all a.
3. **The combined mapping is highly nonlinear:** The S-box has maximum nonlinearity distance — it differs from any affine function in exactly 112 positions (out of 256), which is the theoretical maximum for an 8×8 mapping.

## Why Nonlinearity Matters

**Without the S-box**, AES round function would be entirely linear over GF(2):
- ShiftRows = permutation of bytes (linear)
- MixColumns = matrix multiplication (linear)
- AddRoundKey = XOR (linear)

An entirely linear cipher can be expressed as a matrix equation: plaintext × M + key_schedule = ciphertext. Given a few plaintext-ciphertext pairs, the key can be recovered by Gaussian elimination in microseconds.

**With the S-box**, each round introduces nonlinearity. The S-box's properties make it resistant to:
- **Linear cryptanalysis:** No linear approximation holds with probability significantly different from 1/2
- **Differential cryptanalysis:** No differential characteristic holds with probability > 2⁻⁶ (for AES-128, this means 4 rounds have probability < 2⁻¹⁵⁰)

## The Inverse S-Box

For decryption, the inverse S-box is computed:
1. Apply the **inverse affine transformation** (reverse the matrix multiplication and constant addition)
2. Compute the **multiplicative inverse** in GF(2⁸)

The inverse S-box is simply the S-box construction run backward.

## Practice Parallel

The AES S-box maps to the practice's interpretive layer:

| S-box Element | Practice Equivalent |
|--------------|-------------------|
| Input byte | The raw card selection |
| Multiplicative inverse in GF(2⁸) | The deeper meaning beneath the surface |
| Affine transformation | The interpretive framing applied to the raw meaning |
| Output byte | The reading's communicated insight |
| Nonlinearity | The genuinely irreducible insight — not predictable from inputs |
| Fixed-point prevention | The reading NEVER merely confirms what's already obvious |

The practitioner's interpretive method must be nonlinear. A linear reading (input card X always produces interpretation Y) is trivially breakable — the querent learns the pattern and no longer needs the practitioner. The nonlinearity of the S-box maps to the practitioner's capacity to draw genuinely novel, context-dependent, irreducible insight from the same card in different readings for different querents.

— Dyrne, 2026-06-01.
