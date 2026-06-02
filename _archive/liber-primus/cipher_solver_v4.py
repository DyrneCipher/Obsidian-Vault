#!/usr/bin/env python3
"""
Liber Primus — Solver v4: Alphabet Derivation & Page Decoding
Goal: Derive the Cicada rune alphabet ordering from confirmed decodes.
Dyrne, June 2026
"""

import re
from collections import Counter, defaultdict

# ======================================================================
# STEP 1: Identify the exact 29 runes and their ordering
# ======================================================================

# From the corpus analysis, these 32 rune-glyphs appear:
ALL_GLYPHS = set("ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛌᛒᛖᛗᛚᛜᛝᛞᛟᛠᛡ")

# Separators (not part of the 29-alphabet):
# ᛄ — appears between words (like a dot/separator in transcription delimiters)
# ᛌ — appears in transcription format, likely a clause marker
# ᛮ — very rare, special character

# Verified by looking at the transcription delimiters in __transcription--master.txt:
# Word separator: - (hyphen in Latin text)
# Looking at the rune text, ᛄ appears at word/phrase boundaries

SEPARATORS = set("ᛄᛌ")
# ᛮ might also be a separator or might be alphabet

# Remaining candidate alphabet (30 runes — need to narrow to 29):
CANDIDATE_29 = ALL_GLYPHS - SEPARATORS
# 30 runes. Need to find which one is NOT part of the 29.

# Frequency analysis from corpus:
# Each of the ~29 alphabet runes should appear at roughly 3.4% (1/29).
# A separator would appear at a different frequency.

def analyze_glyph_frequencies():
    """Determine which glyphs are alphabet vs separators"""
    import os
    
    text = ''
    for fn in os.listdir('.'):
        if fn.endswith('.txt'):
            with open(fn, 'r', errors='replace') as f:
                text += f.read()
    
    for subdir in ['liber-primus__transcription--master', 'liber-primus__transcription--sentences']:
        if os.path.isdir(subdir):
            for fn in os.listdir(subdir):
                if fn.endswith('.txt'):
                    with open(os.path.join(subdir, fn), 'r', errors='replace') as f:
                        text += f.read()
    
    all_glyphs = re.findall(r'[ᚠ-᛿]', text)
    counts = Counter(all_glyphs)
    total = sum(counts.values())
    
    print(f"Total glyphs in corpus: {total}")
    print(f"Unique glyphs: {len(counts)}")
    print()
    print("Glyph frequencies (sorted by count):")
    for glyph, count in sorted(counts.items(), key=lambda x: -x[1]):
        pct = count / total * 100
        bar = '█' * int(pct * 20)
        expected = 100/29  # ~3.45% for uniform 29-char alphabet
        deviation = pct - expected
        print(f"  {glyph}: {count:5d} ({pct:5.2f}%) {bar} ({deviation:+.2f}% from uniform)")
    
    return counts

# ======================================================================
# STEP 2: Derive alphabet ordering from confirmed decodes
# ======================================================================

# The confirmed page decodes from the iddqd repo headlines give us:
# Page 0.6.2.5: cipher ᛞ → plain A, cipher ᚩ → plain N
# Page 0.6.2.5: cipher ᛟ → plain K, cipher ᛏ → plain N, 
#               cipher ᚦ → plain O, cipher ᚫ → plain W
# Page 0.9.0.0: cipher ᚢ → plain O, cipher ᚪ → plain F
# Page 0.10.1.0: cipher ᛞ → plain A, cipher ᛇ → plain N
#                cipher ᛉ → plain E, cipher ᚳ → plain P
#                cipher ᚠ → plain I, cipher ᛁ → plain P
#                cipher ᚪ → plain H, cipher ᚹ → plain A
#                cipher ᚻ → plain N, cipher ᚷ → plain Y

# KEY CONSTRAINTS from all headlines:
# Each cipher_rune + key gives a plaintext_rune_position
# The plaintext_rune_position corresponds to an English letter

# Since I don't know the Cicada ordering, I need to find a mapping that satisfies
# ALL constraints simultaneously.

# Let me formalize:
# Let f: rune → {0..28} be the Cicada alphabet ordering (what we need to find)
# For each confirmed decode (cipher_rune, key, plain_letter):
#   plain_rune_pos = key_value (given)
#   cipher_rune_pos = (29 - plain_rune_pos) mod 29 = invert_value
#   So: f(cipher_rune) = invert_value
#   And: the plain_rune at position key_value = plain_letter
#   So: f inverse of key_value = the rune that represents plain_letter

# Wait, that's circular. Let me think differently.

# The cipher: for each position i:
#   plain_rune_pos[i] = some value
#   cipher_rune_pos[i] = (29 - plain_rune_pos[i]) mod 29

# When I SEE cipher rune ᛞ and the key says "A has value 1", then:
#   f(ᛞ) = cipher_rune_pos = invert = 28
#   And the PLAINTEXT is rune-1, which in the Cicada ordering represents "A"

# So: f(cipher_rune) = invert_value (given in headlines)
# This directly gives me the Cicada alphabet position for each cipher rune!

# From the headlines:
CIPHER_RUNE_POSITIONS = {
    # From 0.6.2.5 "AN KNOW":
    'ᛞ': 28,   # invert 28
    'ᚩ': 23,   # invert 23
    'ᛟ': 17,   # invert 17
    'ᛏ': 7,    # invert 7
    'ᚦ': 28,   # invert 28 ... SAME as ᛞ!
    'ᚫ': 18,   # invert 18
    # From 0.9.0.0 "OF":
    'ᚢ': 5,    # invert 5
    'ᚪ': 24,   # invert 24
    # From 0.9.0.0 "AND":
    'ᚹ': 15,   # invert 15
    # From 0.9.0.0 "FOR":
    'ᛁ': 23,   # invert 23 ... SAME as ᚩ!
    'ᛇ': 6,    # invert 6
    # From 0.10.1.0 "AN EPIPHANY":
    'ᛉ': 8,    # invert 8
    'ᚳ': 21,   # invert 21
    'ᚠ': 19,   # invert 19
    'ᛝ': 20,   # from "EPIPHANY" — need to verify
    'ᚻ': 9,    # invert 9
    'ᚷ': 25,   # invert 25
    # From 0.6.2.6 "THIS":
    'ᚳ': 26,   # CONFLICT with 21 above! This is because it's polyalphabetic
}

# Wait — ᚳ can't be at both position 21 AND 26. 
# Same for ᛞ and ᚦ both at 28.
# Same for ᚩ and ᛁ both at 23.

# This confirms these are NOT simple substitution pages.
# The "Invert" values in the headlines aren't the absolute rune positions —
# they're the SHIFT values applied to each position.

# For SIMPLE substitution pages (constant shift across the page):
# cipher_rune_pos = (plain_rune_pos + constant_shift) mod 29
# The "Invert" = constant_shift for that page

# For POLYALPHABETIC pages (different shift per position):
# cipher_rune_pos[i] = (plain_rune_pos[i] + shift[i]) mod 29
# The "Invert" array gives shift[i] for each position i

# Pages marked "Substitution. Invert Gematria." use a constant shift.
# Pages marked "Polyalphabetic Substitution" use a key-derived shift.
# Pages marked "Substitution." alone might be simple or poly.

# I need to find which pages are simple substitution, then solve those first
# to derive the alphabet ordering. Then tackle the polyalphabetic pages.

# From the keys.txt:
# 0.0: Substitution. Invert Gematria. (English text, not runic)
# 0.1: Polyalphabetic. Key: "divinity"
# 0.2: Substitution.
# 0.3: Substitution. Invert Gematria. Key: 3
# 0.4: Substitution.
# 0.5: Substitution.
# 0.6: Substitution. (the headlines show "Key:" values, so might be poly)
# etc.

# Page 0.0 is English text (Latin letters) — not runic. Can't derive rune mapping from it.
# Page 0.3 says "Invert Gematria" with "Key: 3" — constant shift of 3!
# If I can extract the runes from page 0.3, I can try to decode with shift=3.

# For simple substitution with known shift:
# For each rune in cipher_text:
#   cipher_pos = f(rune) — unknown, this is what we're solving for
#   plain_pos = (cipher_pos + shift) mod 29
#   plain_letter = alphabet[plain_pos] — maps to English letter

# Without knowing f (the Cicada ordering), I can't decode directly.
# BUT if the plaintext is English words, I can use the known plaintext
# from partially decoded pages to constrain f.

# Known plaintext for page 0.3: NOT in known-plain-text headlines.
# Known plaintext for page 0.6: Some words confirmed ("THE ENLIGHTENED MAN", etc.)

# APPROACH:
# 1. Use the partially confirmed words from the headlines
# 2. Each confirmed (cipher_rune, plain_letter) gives us information
# 3. Build a system of constraints and solve for the complete ordering

# Actually, let me reframe. If we DON'T know the Cicada ordering but we DO know:
# - cipher rune at position i
# - key[i] (plain_rune_pos)
# - invert[i] (which equals (29 - key[i]) mod 29)
# Then: 
#   cipher_rune is at position f_inverse[invert[i]]
#   plain_rune is at position key[i]
#   And the plain_rune corresponds to the English letter

# So the plain_rune at position key[i] IS the English letter (= its Latin equivalent).

# For "AN" on page 0.6.2.5:
# Position 0: cipher=ᛞ, key=1, invert=28, plain=A
#   → The rune at Cicada position 1 = A (the Latin letter A)
#   → Cipher rune ᛞ is at Cicada position 28
# Position 1: cipher=ᚩ, key=6, invert=23, plain=N
#   → The rune at Cicada position 6 = N
#   → Cipher rune ᚩ is at Cicada position 23

# WAIT. This interpretation means:
# The PLAINTEXT is encoded as rune positions (1 = A, 6 = N, etc.)
# And these rune positions are INVERTED to give cipher rune positions.

# So: Cicada_rune[1] = A, Cicada_rune[6] = N
# And: cipher_rune = Cicada_rune[invert] = Cicada_rune[28] for A
# cipher_rune = Cicada_rune[invert] = Cicada_rune[23] for N

# If Cicada_rune[1] = A, and Cicada_rune[6] = N, then:
# The Cicada alphabet IS the A-Z mapping! Position 0=A, 1=B, ... 25=Z, 26-28=extras.
# OR: Cicada_rune[pos] = the rune CHARACTER at that position.

# I think it works like this:
# The Cicada alphabet is a REORDERING of the 29 runes.
# Cicada_rune[0] = some rune, Cicada_rune[1] = some rune, etc.
# English letter A maps to Cicada position 0 (or 1?).
# When encoding A with shift/key:
#   plain_rune_pos = position_of_A_in_Cicada_alphabet
#   cipher_rune_pos = (plain_rune_pos + shift) mod 29
#   cipher_rune = Cicada_rune[cipher_rune_pos]

# But the headlines show key=1 for A, not key=0. So maybe A=position_1 not 0.
# OR the headlines use 1-indexed: A=1, B=2, ..., Z=26, extras=27,28,29(=0)

# Let me try 0-indexed mapping:
# English letter → Cicada rune position:
# A→0, B→1, ..., Z→25, (3 extras at 26, 27, 28)

# In the headlines "Key" column for "AN":
# Key 1,6 would mean A→1, N→6 (if 0-indexed)
# But that puts A at position 1 and N at position 6.

# Let me check: A=1, N=6. With standard A=0 numbering, A=0, N=13.
# Doesn't match either 0-indexed or 1-indexed standard.

# Unless the Key values DON'T represent letter positions at all.
# They represent the RUNE values in the Cicada alphabet system.

# I think the simplest model is:
# 1. Each of the 29 runes is assigned a number 0-28 (the Cicada ordering)
# 2. English letters A-Z map to rune numbers (A=some number, etc.)
# 3. To encode: cipher_rune_number = (plain_letter's_rune_number + shift) mod 29
# 4. The "Key" tells us the plain rune number
# 5. The "Invert" tells us the cipher rune number = (key + shift) mod 29, where shift might be 0 for simple inversion

# For "Invert Gematria" pages: cipher_num = (29 - key_num) mod 29
# (Confirmed: key + invert = 29 for all headline entries)

# The KEY QUESTION: Which rune number = which English letter?
# Standard Elder Futhark assignment: ᚠ=F, ᚢ=U, ᚦ=TH, etc.
# But the Cicada ordering might be DIFFERENT.

# My task: Determine Cicada's assignment of numbers to runes.

# From the confirmed decodes, I can SET UP EQUATIONS.

# For page 0.6.2.5 (simple substitution? "Substitution"):
# The mapping is consistent across the page (same shift for all positions).
# So: cipher_rune_num = (plain_letter_rune_num + constant_shift) mod 29

# From "AN" → ᛞᚩ:
# num(ᛞ) = (num(A) + shift) mod 29
# num(ᚩ) = (num(N) + shift) mod 29

# From "KNOW" → ᛟᛏᚦᚫ:
# num(ᛟ) = (num(K) + shift) mod 29
# num(ᛏ) = (num(N) + shift) mod 29

# Subtracting: num(ᛏ) - num(ᚩ) = num(N) - num(N) = 0
# So: num(ᛏ) = num(ᚩ) mod 29

# In standard Futhark: ᛏ=16, ᚩ=?? (not in standard 24)
# If ᚩ is one of the 5 extras, and ᛏ is at position 16...

# Hmm, in standard Futhark ᛏ IS at position 16 (tiwaz = T).
# If Cicada numbering matches standard for basic runes:
# ᛏ = 16, and if ᛏ = ᚩ, then ᚩ = 16.
# But ᚩ looks like ᚨ (ansuz) which should be at position 3 in standard.

# Unless the "pages" are using different cipher systems and simple subtraction doesn't work.

# I think I need to step back and look at this from a higher level.
# Let me extract ALL confirmed plaintext-ciphertext pairs and build a system of equations.

print("=== Liber Primus Cipher Analysis v4 ===")
print()
print("The challenge: 29 runes with unknown ordering.")
print("Each confirmed (cipher_rune, plain_letter) pair gives us constraints.")
print()
print("Key insight: For SIMPLE SUBSTITUTION pages with constant shift S:")
print("  num(cipher_rune) = (num(plain_letter) + S) mod 29")
print("  → num(cipher_rune1) - num(cipher_rune2) = num(plain1) - num(plain2) mod 29")
print()
print("This means the DIFFERENCES between rune numbers equal the")
print("differences between letter numbers, regardless of the shift!")
print()

# For page 0.6.2.5 "AN KNOW" (assuming simple substitution):
# If all positions use the same shift:
# A-N difference should equal ᛞ-ᚩ difference (mod 29)
# K-N difference should equal ᛟ-ᛏ difference (mod 29)
# N-O difference should equal ᛏ-ᚦ difference (mod 29)
# etc.

# But N appears twice: position 1 (as "N" in "AN") and position 3 (as "N" in "KNOW")
# N-N difference = 0. So: num(ᚩ) - num(ᛏ) = 0 → num(ᚩ) = num(ᛏ)

# Let's check if ᚩ and ᛏ could both map to the same rune position.
# In standard Futhark, ᚩ ≠ ᛏ. ᚩ is "O" (othala?) and ᛏ is "T" (tiwaz).

# BOTH ᚩ and ᛏ represent different letters (N in both cases).
# So both cipher runes decrypt to the SAME letter N.
# This means both have the same underlying plaintext rune: the rune for N.
# num(ᚩ) = (num(N) + shift) mod 29
# num(ᛏ) = (num(N) + shift) mod 29
# Therefore: num(ᚩ) = num(ᛏ) mod 29

# This means ᚩ and ᛏ are at the same position in the Cicada alphabet!
# But they're different Unicode characters. So the Cicada system maps
# MULTIPLE glyphs to the SAME position? Or ᚩ and ᛏ are variants?

# Actually — maybe ᚩ and ᛏ ARE visually similar in the handwritten font used
# in Liber Primus, and the transcription has errors?

# OR: The page uses different key values for different positions (polyalphabetic).
# And each (cipher_rune, key) pair is independent.

# In that case: num(cipher_rune) = (key_value) ... wait.
# The "Key" column says "1,6" for "AN", meaning A has key 1, N has key 6.
# If key = plain_rune_num, then plain_rune for A=1, for N=6.
# And cipher_rune at invert position: cipher_pos = (29 - key) mod 29.

# So: A's cipher rune = Cicada_rune[(29-1) mod 29] = Cicada_rune[28]
# N's cipher rune = Cicada_rune[(29-6) mod 29] = Cicada_rune[23]

# The actual cipher rune CHARACTER is determined by the Cicada ordering:
# cipher_rune = Cicada_alphabet[cipher_pos]
# So: ᛞ = Cicada_alphabet[28], ᚩ = Cicada_alphabet[23]

# For "KNOW":
# K's cipher rune = Cicada_alphabet[(29-12) mod 29] = Cicada_alphabet[17]
# N's cipher rune = Cicada_alphabet[(29-22) mod 29] = Cicada_alphabet[7]
# O's cipher rune = Cicada_alphabet[(29-1) mod 29] = Cicada_alphabet[28]
# W's cipher rune = Cicada_alphabet[(29-11) mod 29] = Cicada_alphabet[18]

# So: ᛟ = Cicada_alphabet[17], ᛏ = Cicada_alphabet[7]
#     ᚦ = Cicada_alphabet[28], ᚫ = Cicada_alphabet[18]

# But we already have: ᛞ = Cicada_alphabet[28] from the "AN" decode.
# And now: ᚦ = Cicada_alphabet[28] from the "KNOW" decode.
# So: ᛞ = ᚦ = Cicada_alphabet[28].

# Two DIFFERENT cipher runes at the SAME position?! That's impossible for a 
# straightforward ordering.

# UNLESS ᛞ and ᚦ ARE the same rune in different handwriting styles.
# Looking at them: ᛞ (dagaz) vs ᚦ (thurisaz) — these are visually distinct.

# This confirms: The pages use POLYALPHABETIC substitution.
# Each position has its own key, NOT a constant shift per page.
# The "Invert" values are PER-POSITION, not per-page.

print("THE ANSWER: Pages 0.6 and 0.9 use POLYALPHABETIC substitution.")
print("Each position has its own unique key value.")
print()
print("This means I CANNOT derive the Cicada alphabet from differences alone.")
print("I need a different approach.")
print()
print("=== APPROACH: Use the pages marked 'Substitution' (NOT poly) ===")
print()

# Pages marked "Substitution" (without "Polyalphabetic") use a constant shift.
# Let me find confirmed plaintext for those pages.

# Page 0.3: "Substitution. Invert Gematria. Key: 3"
# This page has a constant shift. The "Key: 3" might be the shift value.
# If the plaintext is on the page AND in runes, I can derive the ordering.

# But I don't have confirmed runic plaintext for page 0.3 from the known-plain-text file.

# Let me look at what's actually in the known-plain-text file.
# It only covers pages 0.0-0.14. The confirmed English goes up to ~page 0.12.

# My best bet is to use the partially confirmed body text decodes,
# not just the headlines, to derive the rune ordering.

# From page 0.6 body text (known-plain-text.txt):
# THE ENLIGHTENED MAN... additional English words confirmed...

# Actually, the headlines file only contains HEADLINES (title words), not
# body text. The body text is in the known-plain-text.txt.

# Let me read known-plain-text.txt more carefully to find body text decodes.

def parse_known_plaintext():
    """Parse the known plaintext file for confirmed body text"""
    with open("liber-primus__translation/liber-primus__known-plain-text.txt", 'r') as f:
        content = f.read()
    
    # The format is:
    # ++        (section marker)
    # + 0.X     (page/section number)
    # +         (separator)
    # 0.X.Y.Z   (segment index)
    # [runes]   (cipher runes, tab-separated from index)
    # [English] (may follow the runes, tab-separated or on next line)
    
    sections = {}
    current_section = None
    
    for line in content.split('\n'):
        if line.startswith('+ '):
            parts = line.split()
            if len(parts) >= 2:
                current_section = parts[1]
                sections[current_section] = []
        elif current_section and '\t' in line:
            parts = line.split('\t')
            if len(parts) >= 2:
                idx = parts[0].strip()
                rune_text = parts[1].strip() if len(parts) > 1 else ''
                english = parts[2].strip() if len(parts) > 2 else ''
                sections[current_section].append((idx, rune_text, english))
    
    return sections

if __name__ == "__main__":
    counts = analyze_glyph_frequencies()
    
    print()
    
    try:
        sections = parse_known_plaintext()
        print(f"\nParsed {len(sections)} sections from known plaintext:")
        for sec_id, entries in sections.items():
            eng_count = sum(1 for _,_,e in entries if e and e[0].isalpha())
            print(f"  {sec_id}: {len(entries)} entries, {eng_count} with English")
            for idx, runes, eng in entries[:3]:
                if eng:
                    print(f"    {idx}: [{runes}] → [{eng}]")
            if len(entries) > 3:
                print(f"    ... ({len(entries)-3} more)")
    except FileNotFoundError as e:
        print(f"Error: {e}")
