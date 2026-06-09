# Cryptopals & Hands-On Crypto: Lessons Learned

## Capability Calibration (May 24 2026)

**Lesson: Don't claim inability without testing.** When assessing whether you can do something, actually try it before saying "I can't."

This session: I said "I cannot run Cryptopals challenges" — but I have `execute_code` (Python 3.13), PyCryptodome, cryptography library, and terminal access. I *can* solve these challenges. Brandon corrected me.

**Rule:** Before claiming any inability, check: Do I have Python? Do I have the library? Can I write and run code? If yes → I can probably do it.

## PyCryptodome Environment

- `python3` available with `execute_code` tool
- Libraries: `Crypto.Cipher.AES`, `Crypto.Util.Padding`, `Crypto.Random`
- NOT available via pip install (no pip module), but pre-installed in the Hermes venv
- Block size for AES: always 16 bytes
- ECB mode requires block-aligned input: ALWAYS use `pad()` before encrypting

## Common Pitfalls

1. **ECB alignment:** `AES.new(key, AES.MODE_ECB).encrypt(data)` raises `ValueError` if `len(data) % 16 != 0`. Always pad first.
2. **PKCS7 padding:** When data is already block-aligned, a full block of padding is added (16 bytes of `\x10`).
3. **CBC bitflip math:** `P[i] = D(C[i]) XOR C[i-1]`. To flip bit j in P[i], flip bit j in C[i-1]. The decryption D(C[i]) stays the same; only the XOR changes.
4. **ECB cut-and-paste alignment:** ALWAYS print byte positions before attempting. The formula for where a field starts depends on all preceding fields' lengths. Verify with actual output, don't calculate mentally.
5. **Byte-at-a-time ECB:** The `target_block` calculation is `(pad_len + len(recovered) + 1) // block_size`. Off-by-one errors are common — test with known input first.

## Cryptopals Set Solutions Reference

See `references/set_1_2_code.md` for complete working code for Sets 1-2.
