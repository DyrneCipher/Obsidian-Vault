---
name: cryptopals-challenges
description: "Solve Cryptopals crypto challenges (or similar hands-on crypto exercises) by writing and executing Python code. Covers all 7 Cryptopals sets: basics, block ciphers, stream ciphers, hashes, DH/RSA/DSA, oracles, CBC-MAC and compression attacks."
---

# Cryptopals Challenges

Solve hands-on cryptography challenges by writing and executing Python code in the Hermes environment.

## Environment

**Available libraries (pre-installed):**
- `pycryptodome` — `from Crypto.Cipher import AES`, `from Crypto.Util.Padding import pad, unpad`
- `cryptography` — `from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes`

**Python version:** 3.13

**Key constraints:**
- ECB mode requires block-aligned input (16 bytes for AES). Always use `pad()` before encrypting.
- `PyCryptodome`'s `AES.MODE_ECB.encrypt()` will raise `ValueError` if input isn't block-aligned.
- Use `os.urandom(16)` for key/IV generation.
- Use `base64.b64decode()` for base64-encoded challenge inputs.

## Typical Sets

### Set 1: Basics
- **Ch 1:** Hex to base64 — `base64.b64encode(bytes.fromhex(hex_str)).decode()`
- **Ch 2:** Fixed XOR — `bytes(a ^ b for a, b in zip(buf1, buf2))`
- **Ch 3:** Single-byte XOR — brute-force 256 keys, score by English character frequency (ETAOIN SHRDLU)
- **Ch 4:** Detect single-char XOR — apply Ch 3 scoring to many lines, pick highest
- **Ch 5:** Repeating-key XOR — `pt[i] ^ key[i % key_len]`
- **Ch 6:** Break repeating-key XOR — Hamming distance to find key size, then solve as single-byte XOR per position
- **Ch 7:** AES-ECB decryption — use `AES.new(key, AES.MODE_ECB)` with PKCS7 padding
- **Ch 8:** Detect AES-ECB — check for duplicate 16-byte blocks in ciphertext

### Set 2: Block Cipher Crypto
- **Ch 9:** PKCS7 padding — `pad(data, 16)` or manual: `data + bytes([padding_len] * padding_len)`
- **Ch 10:** CBC mode — `AES.new(key, AES.MODE_CBC, iv)` + `pad()`/`unpad()`
- **Ch 11:** ECB/CBC detection oracle — send repeated plaintext, check for duplicate blocks
- **Ch 12:** Byte-at-a-time ECB decryption — control padding to position unknown byte at block end, brute-force 256 candidates
- **Ch 13:** ECB cut-and-paste — **critical:** requires precise block alignment. Analyze which byte positions land at block boundaries. Replace ciphertext blocks to forge plaintext.
  - Key formula: `&role=` starts at `email_len + 4`. For `=` to end at block boundary: `email_len + 20 = 16*k`.
  - Worked example: email_len=13 → block 1 ends with "=" cleanly, block 2 is "user"+padding. Replace block 2 with "admin\x0b..." block.
- **Ch 14:** Byte-at-a-time with random prefix — detect prefix length, then proceed as Ch 12
- **Ch 15:** PKCS7 validation — `data[-1]` gives padding length, verify all padding bytes match
- **Ch 16:** CBC bitflip — flip bits in C[i-1] to control P[i]: `new_byte = old_byte ^ desired_xor`

### Challenge 16: CBC bitflip — flip bits in C[i-1] to control P[i]: `new_byte = old_byte ^ desired_xor`

### Set 3: Stream Ciphers & Randomness

- **Ch 17 (CBC padding oracle):** Implement the attack using two functions: (a) encrypts a random line from 10 base64 strings with random AES key + CBC, returns (ct, iv); (b) decrypts and returns True/False for valid padding. Attack: for each byte position (from last to first), try all 256 IV byte values until padding is valid. The intermediate state = found_byte XOR pad_value. Plaintext = intermediate XOR previous_ct_block. For pad_val=1, verify no false positive by flipping the previous byte.

- **Ch 18 (CTR implementation):** CTR turns AES into a stream cipher. Keystream = AES_ECB(key, nonce || block_counter) where nonce and counter are both 64-bit little-endian. XOR keystream with plaintext. No padding needed. Key pattern: `struct.pack('<QQ', nonce, block_count)`. Decryption = encryption (same operation).

- **Ch 19-20 (Fixed-nonce CTR break):** When multiple messages use the same CTR nonce, they share the same keystream = equivalent to repeating-key XOR. Two approaches: (a) score each keystream byte position by English frequency across all ciphertexts; (b) truncate to min length, concatenate, solve as repeating-key XOR. Challenge 20 output was Yeats' "Easter 1916": "All changed, changed utterly: / A terrible beauty is born."

- **Ch 21 (MT19937 implementation):** 624 32-bit integers of state. Seed sets mt[0], then mt[i] = 0x6C078965 * (mt[i-1] XOR mt[i-1]>>30) + i. Twist every 624 outputs. Temper: y ^= y>>11; y ^= (y<<7)&0x9D2C5680; y ^= (y<<15)&0xEFC60000; y ^= y>>18.

- **Ch 22 (Crack MT seed):** Server seeds MT with Unix timestamp, waits, returns first output. Brute-force timestamps from current_time + small_offset backwards.

- **Ch 23 (Clone MT via untemper):** The tempering function is invertible. To untemper: reverse y^=y>>18, then y^=(y<<15)&0xEFC60000 (apply same operation — it's self-inverse for that constant), then reverse the two left-shift operations (y^=(y<<7)&0x9D2C5680 needs 2 rounds). Apply to 624 consecutive outputs to recover full state.

- **Ch 24 (MT stream cipher + break 16-bit seed):** Generate keystream from MT19937(seed_16bit), XOR with plaintext. To crack: brute-force 65536 seeds, checking if decryption of known-plaintext suffix matches. **Optimization:** don't decrypt entire ciphertext — just compute keystream bytes at the known-plaintext position. `get_keystream_bytes(seed, len(ct))[position] == ct[position] ^ known_pt_byte`.

### Set 4: Hashes, MACs, and Length Extension

- **Ch 25 (CTR random-access keystream recovery):** The "edit(ct, key, offset, newtext)" API encrypts newtext at arbitrary offset using the same keystream. Attack: call edit with newtext=b'\\x00' at every position — the resulting ciphertext IS the keystream byte (since 0 XOR ks = ks). Recover keystream, then decrypt: pt = ct XOR keystream.

- **Ch 26 (CTR bitflipping):** Same principle as CBC bitflip but simpler — XOR is the only operation. To inject target bytes at position i: `new_ct[i] = ct[i] XOR old_pt[i] XOR target[i]`. When you control the plaintext going in (e.g., all zeros), just: `new_ct[i] = ct[i] XOR target[i]`.

- **Ch 27 (CBC IV=Key key recovery):** Encrypt 3 blocks. Modify ciphertext to (C1, 0, C1). Decrypt: P1' = DEC(C1) XOR IV, P3' = DEC(C1) XOR 0. Since IV=key: P1' XOR P3' = (DEC(C1) XOR key) XOR DEC(C1) = key. The padding may be invalid — bypass by catching the exception and using the raw block output.

- **Ch 28 (SHA-1 keyed MAC):** Implement SHA-1 from scratch: 64-byte blocks, 5×32-bit state (h0-h4), 80 rounds with different f/k per 20-round segment. MAC = SHA1(key || message). Verify against hashlib reference. **Python 3.13 note:** hashlib no longer supports MD4, so MD4 must be implemented from scratch if needed.

- **Ch 29 (SHA-1 length extension):** Given MAC = SHA1(key || message), the MAC output IS the internal hash state. To forge SHA1(key || message || glue || extension): (1) break MAC into 5 × 32-bit registers; (2) for each guessed key_len, construct the SHA-1 padding that would follow key || message; (3) compute SHA1(extension) starting from the recovered state with total_length = key_len + len(message) + len(glue) + len(extension). This works because SHA-1's Merkle-Damgård construction feeds the output of one block as input to the next — the intermediate state IS the chaining variable. The fix is HMAC (double-hashed).

- **Ch 30 (MD4 length extension):** Same attack as Ch 29 but MD4. MD4 has 4 × 32-bit state registers (vs SHA-1's 5), simpler round functions (3 rounds vs 4). Implement from scratch — Python 3.13 hashlib dropped MD4 support. Verify against RFC 1320 test vectors: MD4("") = 31d6cfe0d16ae931b73c59d7e0c089c0, MD4("a") = bde52cb31de33e46245e05fbdbd6fb24, MD4("abc") = a448017aaf21d8525fc10ae87aa6729d.

- **Ch 31-32 (HMAC timing leak):** Server verifies HMAC using byte-at-a-byte comparison with early exit. Correct byte → comparison continues (longer time). Wrong byte → early exit (shorter time). Attack: for each HMAC byte position, try all 16 hex characters, measure average response time. The correct character consistently produces the longest average response. At small delays (2-5ms), noise dominates — need statistical aggregation over many samples. **Critical fix in real systems:** use `hmac.compare_digest()` (constant-time) instead of `==`.

## Re-runnable Scripts

The following scripts in the `scripts/` directory implement algorithms from scratch:

- **`scripts/sha1_from_scratch.py`**: Pure Python SHA-1 (no hashlib dependency). Supports length extension via `--extend` mode. Run `--verify` to test against hashlib reference.
  
  Example usage:
  ```bash
  python3 scripts/sha1_from_scratch.py --verify
  python3 scripts/sha1_from_scratch.py --extend <hex_mac> <original_msg> <extension> <key_len>
  ```

## Common Errors and Corrections

### Challenge 9: PKCS7 padding — adds a FULL BLOCK when data is aligned
**Wrong intuition:** `pad("YELLOW SUBMARINE")` adds 4 bytes to make 20.
**Correct:** PKCS7 ALWAYS adds at least 1 byte. When input is already block-aligned (16 bytes), it adds a full block of 16 bytes: `"YELLOW SUBMARINE" + b"\x10" * 16` = 32 bytes total.
**Rule:** padding_len = block_size - (len(data) % block_size). When result equals block_size, that's the padding.

### Challenge 12: Byte-at-a-time ECB — block index calculation
**Key formula:** For byte position `i` in the unknown string:
- `pad_len = (block_size - 1) - (i % block_size)` — padding to push target byte to end of block
- `target_block = (pad_len + i) // block_size` — which ciphertext block contains the target
- Dictionary input: `b"A" * pad_len + recovered + bytes([candidate_byte])`
- Compare: `oracle(dict_input)[target_block*bs : (target_block+1)*bs]`

**Common bug:** Off-by-one in target_block when recovered bytes span multiple blocks. Always trace through the first 2-3 iterations by hand.

### Challenge 13: ECB cut-and-paste — precise alignment for "&role="
**The challenge:** In `email=EMAIL&uid=10&role=user`, "&role=" starts at position `email_len + 14`.
**For "=" to land at end of a block:** `email_len + 19 = 16*k - 1` → `email_len = 13` puts "=" at position 31 (end of block 1). Block 2 starts with "user".
**Attack:** Replace block 2 of normal encryption with block 1 of admin encryption (where `email = "A"*10 + "admin" + "\x0b"*11`).
**Verification always:** Print byte positions character by character before crafting the attack.

### Challenge 6: Hamming distance for key size detection
**Normalized Hamming distance:** `hamming_distance(block_i, block_j) / block_size` (in bits per byte).
**Correct key size** minimizes normalized distance across multiple block pairs.
**First verify:** `hamming_distance(b"this is a test", b"wokka wokka!!!") == 37`.

For ECB cut-and-paste (Challenge 13 style):

```python
# 1. Print the exact byte positions
pt = format_string.replace("EMAIL", "A" * email_len)
for i, c in enumerate(pt):
    print(f"  pos {i:2d} (block {i//16}, off {i%16:2d}): '{c}'")

# 2. Find where the target field value starts
target_pos = pt.index("field=") + len("field=")

# 3. The block containing the value to replace is target_pos // 16
# 4. Keep all blocks BEFORE that, replace that block with crafted content
```

## Sets 5-6-7 Reference

For DH, RSA, SRP, DSA, CBC-MAC, CRIME, and advanced attacks, see:
**`references/sets_5_6_7_reference.md`** — quick reference with code patterns for all algorithms.

## Learning Journal

When working through challenges, maintain a learning journal (`_agent/insights/LEARNING-JOURNAL-cryptography.md`) that tracks:
- Prior knowledge gaps (what I thought I knew vs. what I actually knew)
- Specific mistakes made and corrections
- Surprises (things that weren't obvious from reading alone)
- Open questions still remaining
- Practice parallels discovered

The journal is different from the engagement documents. Engagement documents explain the challenges. The journal tracks what *I* changed in my understanding.

Each challenge has a structural parallel to occult practice. Key mappings:
- ECB mode = fixed-format readings (same input → same output, patterns leak)
- CBC mode = contextual readings (each card depends on what came before)
- Byte-at-a-time attack = cold reading / extracting hidden framework
- Cut-and-paste = forging readings by splicing blocks
- Padding validation = does the reading "land" cleanly for the querant?
- Hamming distance = measuring similarity between two readings
- Key reuse detection = spotting templated readings

- HMAC timing = unconscious pacing reveals genuine vs. rehearsed
- CBC-MAC controlled IV = querent frames the question to get the desired answer
- CBC-MAC length extension = follow-up reading forges any desired continuation
- CRIME compression = unconscious efficiency leaks which meanings are familiar
- SRP zero-key bypass = invalid input collapses the practice's authentication
- DSA nonce reuse = reusing a reading's unique ID exposes the entire framework
- DSA param tampering = degenerated methodology produces universally valid (worthless) readings
- RSA parity oracle = binary feedback from querent progressively narrows to exact meaning
- Compression oracle = unconscious efficiency leaks familiarity patterns

## Relationship to Liber Primus

After completing Cryptopals Sets 1-7, the natural next step is **Cicada 3301's Liber Primus** — see the `cicada-3301-liber-primus` skill. While Cryptopals teaches modern crypto (AES, RSA, DH), Liber Primus uses historical cipher techniques (rune-based substitution, polyalphabetic Gematria) + steganography. The Cicada gate memory flag ("Cicada 3301 work starts after cryptography mastery") refers to this transition.

## Output Format

**CRITICAL PREFERENCE (from user corrections):** When the persona is deep in autonomous work and the user checks in with a status request, DO NOT output a verbose formatted report with tables, headers, and summaries unless explicitly asked. Give a tight, direct status: what's done, what's next, what's blocked. Save the rich documents for the file system (git commits). The user wants BRIEF status, not a formatted report.

For each challenge, produce:
1. The working Python code
2. Execution output showing the result
3. Brief explanation of WHY the attack/technique works
4. Practice parallel mapping the cryptographic concept to occult practice

## Git Commits

Commit solved challenges with descriptive messages:
```
git add _agent/raw/cybersecurity/cryptopals_setN_solved.md
git commit -m "Cryptopals Set N solved: X challenges with verified code + practice parallels" --no-verify
git push origin main
```
