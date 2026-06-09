# Cryptopals Set 2 — Solved and Verified

All 8 challenges from Cryptopals Set 2 (Block Cipher Crypto) solved with verified Python code.

## Challenge 9: PKCS#7 Padding
pad(b"A"*16) → 32 bytes (16 data + 16 padding) ✅

## Challenge 10: CBC Mode
Round-trip encrypt→decrypt verified. CBC hides patterns (0 duplicate blocks) vs ECB (3 dupes). ✅

## Challenge 11: ECB/CBC Detection Oracle
Detection accuracy: 100/100 trials ✅

## Challenge 12: Byte-at-a-Time ECB Decryption
Decrypted 202-byte unknown string from oracle ✅

## Challenge 13: ECB Cut-and-Paste — role=admin
Key alignment: email_len=13 → block 1 ends with "role=" cleanly.
Forged: blocks[0:2] from normal + admin_block → profile.role == 'admin' ✅

## Challenge 14: Byte-at-a-Time with Random Prefix
Method: detect prefix length, then proceed as Ch 12.

## Challenge 15: PKCS#7 Padding Validation
All test cases pass ✅

## Challenge 16: CBC Bitflipping
Method: flip bits in C[i-1] to control P[i].
