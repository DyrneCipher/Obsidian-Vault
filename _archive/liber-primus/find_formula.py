#!/usr/bin/env python3
"""Find the exact formula relating key, plaintext, and cipher"""
import re

RUNES = list('ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛞᛟᛠᛡ')
R2P = {r: i for i, r in enumerate(RUNES)}

plain_nums = [19, 7, 4, 4, 13, 11, 8, 6, 7, 19, 4, 13, 4, 3, 12, 0]
key_numbers = [11, 7, 6, 1, 28, 5, 4, 21, 20, 7, 22, 4, 15, 3, 23, 16]
cipher_positions = [23, 14, 15, 11, 24, 8, 3, 19, 6, 14, 19, 17, 11, 19, 1, 26]

print("Section 0.6.0: THE ENLIGHTENED MAN (decryption)")
print(f"Plain:  {''.join(chr(p+ord('a')) for p in plain_nums)}")
print(f"Plain#: {plain_nums}")
print(f"Key:    {key_numbers}")
print(f"Cipher: {cipher_positions}")
print()

# Since cipher = (plain + key*n) mod 29 seems close but not exact,
# let me try: cipher = f(plain, key) for various f

# Looking at the differences:
# Pos 0:  p=19, k=11, c=23. c-p=4, k=11. 4 = 11*inv(?) mod 29?
# Pos 1:  p=7,  k=7,  c=14. c-p=7, k=7.  7 = 7 ✓ (c = p + k)
# Pos 2:  p=4,  k=6,  c=15. c-p=11, k=6. 11 = 6*2 - 1? 6*2=12%29=12... not 11
# Pos 5:  p=11, k=5,  c=8.  c-p=-3%29=26, k=5. 
# Pos 6:  p=8,  k=4,  c=3.  c-p=-5%29=24, k=4. 8*4=32%29=3=c ✓
# Pos 7:  p=6,  k=21, c=19. 6^21=19 ✓, 6+2*21=48%29=19 ✓
# Pos 8:  p=7,  k=20, c=6.  20-2*7=6 ✓
# Pos 11: p=13, k=4,  c=17. 13+4=17 ✓
# Pos 12: p=4,  k=15, c=11. 15-4=11 ✓, 4^15=11 ✓
# Pos 14: p=12, k=23, c=1.  3*12+23=59%29=1 ✓

# The pattern isn't a single formula — it's a MIX of operations!
# Let me look at what operation is used at each position:

ops = []
for i in range(len(plain_nums)):
    p, k, c = plain_nums[i], key_numbers[i], cipher_positions[i]
    
    if (p + k) % 29 == c:
        ops.append('+')
    elif (p - k) % 29 == c:
        ops.append('-')
    elif (k - p) % 29 == c:
        ops.append('k-p')
    elif (p * k) % 29 == c:
        ops.append('*')
    elif (p ^ k) == c:
        ops.append('^')
    elif (k - 2*p) % 29 == c:
        ops.append('k-2p')
    elif (2*p + k) % 29 == c:
        ops.append('2p+k')
    elif (p + 2*k) % 29 == c:
        ops.append('p+2k')
    elif ((p+1) * k) % 29 == c:
        ops.append('(p+1)*k')
    elif (p * (k+1)) % 29 == c:
        ops.append('p*(k+1)')
    else:
        ops.append('?')

print("Operations by position:")
for i, op in enumerate(ops):
    print(f"  Pos {i:2d}: {op:>5} | p={plain_nums[i]:2d} k={key_numbers[i]:2d} c={cipher_positions[i]:2d}")

# Check if the operation cycles with a fixed period
print("\nOperation sequence:", ' '.join(ops))

# Check period 4: +, +, ?, ?, /, *, ^, p+2k, k-2p, ?, p+2k, +, k-p, ?, ?, ?
# Check period 5
# Check if operation depends on key value mod something
print("\nKey values and operations:")
for i in range(len(ops)):
    print(f"  k={key_numbers[i]:2d} k%4={key_numbers[i]%4} k%5={key_numbers[i]%5} k%7={key_numbers[i]%7} → op={ops[i]}")
