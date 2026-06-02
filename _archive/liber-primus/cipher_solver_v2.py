#!/usr/bin/env python3
"""
Liber Primus — Extended Cipher Solver
Handles polyalphabetic substitution and key derivation.
"""

from collections import Counter

RUNES_STR = "ᚠᚢᚦᚨᚱᚲᚷᚹᚺᚾᛁᛃᛇᛈᛉᛊᛏᛒᛖᛗᛚᛜᛞᛟ"

# The 29 runes (standard Futhark order — Cicada may use different ordering)
# These are 24 elder futhark + what 5 extras?
# Looking at the runes in the text, I also see: ᛡ ᚣ ᛠ
# That's 24 + 3 = 27... need 2 more

# Let's identify ALL unique runes in the corpus
import re

def extract_all_runes(text):
    """Extract all unique rune characters"""
    return set(re.findall(r'[ᚠ-᛿]', text))

def get_standard_rune_names():
    """Standard Elder Futhark with names"""
    runes = "ᚠᚢᚦᚨᚱᚲᚷᚹᚺᚾᛁᛃᛈᛉᛊᛏᛒᛖᛗᛚᛜᛞᛟ"
    names = ["fehu", "uruz", "thurisaz", "ansuz", "raido", "kenaz", "gebo",
             "wunjo", "hagalaz", "nauthiz", "isa", "jera", "peorth", "algiz",
             "sowilo", "tiwaz", "berkanan", "ehwaz", "mannaz", "laguz", "ingwaz",
             "dagaz", "othala"]
    return dict(zip(runes, names))

def test_simple_substitution(ciphertext_runes, plaintext, alphabet_size=29):
    """
    Test if ciphertext = shift(plaintext_rune) for a constant shift.
    If so, the differences should all be the same.
    """
    if len(ciphertext_runes) != len(plaintext):
        return None
    
    # For each possible mapping of runes to numbers, check consistency
    shifts = []
    for cr, pl in zip(ciphertext_runes, plaintext):
        if cr in RUNES_STR and pl in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            cr_val = RUNES_STR.index(cr)
            # Don't know pl's rune value yet...
            pass
    return None

def analyze_page_06_2_5():
    """
    Deep analysis of page 0.6.2.5
    
    Cipher: ᛞᚩ ᛟᛏᚦᚫ
    Plain:  AN KNOW
    
    Headlines say:
    Key: 1,6 | Invert: 28,23 for "AN"
    Key: 12,22,1,11 | Invert: 17,7,28,18 for "KNOW"
    
    Theory: Invert = 29 - Key (mod 29)
    Check: 29-1=28 ✓, 29-6=23 ✓, 29-12=17 ✓, 29-22=7 ✓, 29-1=28 ✓, 29-11=18 ✓
    
    So the "Key" IS the plaintext rune number, and "Invert" IS the ciphertext rune number.
    
    This means:
    - A (plaintext) has rune number 1 → cipher rune at position 28 in the alphabet
    - N (plaintext) has rune number 6 → cipher rune at position 23
    etc.
    
    The cipher is: cipher_rune_pos = (29 - plaintext_rune_pos) mod 29
    
    So the "Key" tells us: for each English letter, what is its corresponding rune number?
    A=1, N=6, K=12(?), O=1, W=11
    
    Wait, that's A=1, but O also = 1? That can't be right for a 1:1 mapping.
    
    Unless... the "Key" is NOT the English letter's rune number but the POSITION IN THE KEY STREAM.
    
    Page 0.1 says: Key: "divinity" → (23,10,1,10,9,10,16,26)
    These are the rune numbers for the word "DIVINITY" in the Cicada rune alphabet.
    
    So the key is a word/phrase, converted to rune numbers.
    Each letter of the key determines the shift for the corresponding position of the plaintext.
    
    Shift at position i = key_rune_num[i mod key_len]
    cipher_rune_num[i] = (plaintext_rune_num[i] + shift[i]) mod 29
    OR
    cipher_rune_num[i] = (plaintext_rune_num[i] - shift[i]) mod 29
    OR  
    cipher_rune_num[i] = (29 - plaintext_rune_num[i] + shift[i]) mod 29
    """
    
    print("=== Page 0.6.2.5 Analysis ===")
    print()
    
    # For "AN" (first 2 chars):
    # Key: 1,6  Invert: 28,23
    # If cipher = (29 - plain) mod 29, then:
    # plain_rune for A = 1, cipher_rune for A = 28 = (29-1) = ᚠ? 
    # Actually cipher rune is ᛞ, and (29-1)=28, but ᛞ is at position 22 in standard Futhark
    
    # Hmm, let me check what rune is at position 28 in standard Futhark:
    if len(RUNES_STR) >= 23:
        print(f"Standard Futhark position 22 (ᛞ): {RUNES_STR[22]}")
    
    # The issue is that I don't know the Cicada rune ordering yet.
    # Let me try a different approach: use the confirmed mappings to BUILD the ordering.
    
    # From the "Key" values:
    # Key says A=1. This means: the rune that represents A is at position 1 in the Cicada ordering.
    # Key says N=6. The rune that represents N is at position 6.
    # Key says K=12. The rune that represents K is at position 12.
    # Key says O=1. ALSO position 1. But A is already position 1!
    
    # Unless the key has nothing to do with which rune = which letter.
    # The key might be just a stream of numbers for the cipher shift.
    
    # Let me re-examine: the headlines show
    # "Key: 1,6" for "AN"
    # "Invert: 28,23" for "AN"
    # Relationship: 1+28=29, 6+23=29. The "invert" is mathematically 29-key.
    # So the cipher is simply: cipher_value = (29 - key_value) mod 29
    
    # But then what is the "key"? It represents the PLAINTEXT somehow.
    # If key is the plaintext runes, then:
    # rune-1 represents A, rune-6 represents N
    # rune-12 represents K, rune-22 represents N (again N? different from 6?)
    # rune-1 represents O (but A was also 1?)
    # rune-11 represents W
    
    # YES — N appears at positions 6 AND 22. Same letter, two different rune numbers.
    # And A and O both at position 1.
    # This means: THE PLAINTEXT IS ALSO IN RUNES, not in English letters directly.
    
    # The key for "KNOW":
    # K=12, N=22, O=1, W=11
    # These are rune positions. So K is rune-12, N is rune-22, O is rune-1, W is rune-11
    # Combined with "AN": A=1, N=6
    # So A=rune-1, and O=rune-1 too. Same rune for A and O? That seems wrong.
    
    # WAIT — maybe the headline doesn't directly show the English word.
    # Maybe it shows a RUNE word that MEANS "AN KNOW" but the rune-language grammar is different.
    
    # OR most likely: "Clear text F is not encrypted" — some pages have a different structure.
    # Page 0.6.0 is a DIFFERENT cipher type from page 0.6.2.5

    # Let me focus on the "Invert Gematria" pages where cipher = (29 - plain) mod 29
    # On those pages, if I know the plaintext, I can derive the rune ordering.
    
    # From page 0.5.0 (headline only, no English given), I can't derive the mapping.
    # From page 0.6.2.5, I need the FIRST word "AN" to be confirmed.
    
    # The headlines file SAYS the decode is "AN KNOW", so I'll take that as given.
    # A=position_1, N=position_6, K=position_12, N=position_22, O=position_1, W=position_11
    
    # N at both 6 and 22? Two different rune positions for the same letter?
    # No — wait. Reading the headlines more carefully:
    
    # 0.6.2.5 has headline: ᛞᚩ (2 runes) and ᛟᛏᚦᚫ (4 runes)
    # English say: "AN" (2 letters) and "KNOW" (4 letters)
    # Each rune maps to one English letter (1:1)
    # ᛞ=A, ᚩ=N, ᛟ=K, ᛏ=N, ᚦ=O, ᚫ=W
    
    # The Key gives the RUNE NUMBER for each English letter:
    # A→key 1, N→key 6 (for the first N)
    # K→key 12, N→key 22 (for second N), O→key 1, W→key 11
    
    # A and O both have key 1 — meaning both A and O are represented by rune-1?
    # That's impossible for a 1:1 rune↔letter mapping.
    
    # Unless the key doesn't map to rune position. Unless the key is arbitrary and the
    # "Invert" is the actual substitution cipher value.
    
    # Let me try: cipher_rune_number = Invert_value (directly)
    # Then: ᛞ has number 28, ᚩ has number 23, ᛟ→17, ᛏ→7, ᚦ→28, ᚫ→18
    
    # And the English is AN KNOW
    # So rune-28 = A, rune-23 = N, rune-17 = K, rune-7 = N, rune-28 = O, rune-18 = W
    
    # But then A = rune-28 and O = rune-28. Same rune for different letters?
    # And N = rune-23 AND rune-7? Different runes for same letter?
    
    # This makes no sense for a simple substitution.
    
    # NEW THEORY: The runes don't map to English letters at all.
    # The runes are a LANGUAGE. ᛞᚩ is a word in the rune-language that means "AN".
    # The rune-language has its own grammar and vocabulary.
    # The KEY tells you how to translate each individual rune within that word.
    
    # For ᛞᚩ = "AN":
    # ᛞ with key=invert 28 = letter A
    # ᚩ with key=invert 23 = letter N
    
    # For ᛟᛏᚦᚫ = "KNOW":
    # ᛟ with invert 17 = K
    # ᛏ with invert 7 = N
    # ᚦ with invert 28 = O  ← same invert as A above gives O?
    # ᚫ with invert 18 = W
    
    # So the same invert value (28) can give A OR O depending on position.
    # This is surely polyalphabetic — the shift changes with each position.
    
    # THE KEY STREAM DETERMINES THE SHIFT AT EACH POSITION.
    # The "Invert" values in the headlines = the KEY STREAM VALUES.
    
    # "Invert" of 28 at position 0 means shift by 28 → A
    # "Invert" of 28 at position 3 means shift by 28 → O
    # But if applied to DIFFERENT base runes, same shift gives different results!
    
    # So: each cipher_rune has an underlying value.
    # plaintext_rune_value = (cipher_rune_value + shift) mod 29
    # where shift comes from the key stream (the "Invert" values)
    
    # To decode: I need to know the underlying cipher rune values.
    # I need the Cicada rune ordering for that.
    
    # Since the cipher runes are given (ᛞ, ᚩ, ᛟ, ᛏ, ᚦ, ᚫ), and I know the
    # "Invert" (28, 23, 17, 7, 28, 18), I can say:
    # plaintext_rune = (cipher_rune_value + invert_value) mod 29
    
    # For this to work, cipher_rune_value is the position in the Cicada alphabet.
    # If Cicada alphabet = standard Futhark, then:
    # ᛞ = position 22, ᚩ = position 23, ᛟ = position 24 (not in standard!)
    
    # Wait, standard Futhark only has 24 runes. Liber Primus has 29.
    # Let me list what runes actually appear in the ciphertext.
    
    cipher_chars = "ᛞᚩᛟᛏᚦᚫ"
    print("Cipher runes:", cipher_chars)
    for r in cipher_chars:
        if r in RUNES_STR:
            print(f"  {r}: pos {RUNES_STR.index(r)} in standard Futhark")
        else:
            print(f"  {r}: NOT in standard Futhark")
    
    # ᚠ=0, ᚢ=1, ᚦ=2, ᚨ=3, ᚱ=4, ᚲ=5, ᚷ=6, ᚹ=7, ᚺ=8, ᚾ=9
    # ᛁ=10, ᛃ=11, ᛇ=12, ᛈ=13, ᛉ=14, ᛊ=15, ᛏ=16, ᛒ=17, ᛖ=18, ᛗ=19
    # ᛚ=20, ᛜ=21, ᛞ=22, ᛟ=23
    # That's only 24.
    
    # The headlines also reference runes like: ᛡ ᚣ ᛠ
    # These are NOT in standard 24 Futhark.
    # Positions 24-28 must be: ᛡ, ᚣ, ᛠ, ?, ?
    
    print("\nExtra runes seen in headlines: ᛡ ᚣ ᛠ")
    print()
    
    # I need ALL unique runes from the full corpus to build the 29-char alphabet.
    
    print("The 'Key' values in the headlines (1,6,12,22,1,11) are the PLAINTEXT rune positions.")
    print("The 'Invert' values (28,23,17,7,28,18) satisfy: key + invert = 29 (mod 29)")
    print("This means the cipher is: cipher_pos = (29 - plain_pos) mod 29")
    print()
    print("So: plain_pos = (29 - cipher_pos) mod 29")
    print("If I know the Cicada rune ordering, I can decode directly!")
    print()
    
    # From "AN KNOW" with key 1,6,12,22,1,11:
    # These are the PLAINTEXT rune positions for A,N,K,N,O,W... wait
    # But this contradicts — A and O both at position 1, N at both 6 and 22.
    
    # UNLESS the plaintext positions AREN'T letter positions but something else.
    # Perhaps the plaintext itself is a sequence of 29-rune-alphabet values,
    # each value shifts to a different cipher rune via the inversion formula.
    
    # Then positions 1, 6, 12, 22, 1, 11 in the rune alphabet spell out the answer
    # in RUNE LANGUAGE, not English.
    
    # The English "AN KNOW" is just the TRANSLATION of the rune message.
    # The rune message at positions 1,6,12,22,1,11 says something like
    # [rune-1][rune-6][rune-12]... which translates to "AN KNOW" in rune-language.
    
    print("=== THE KEY INSIGHT ===")
    print("The plaintext is in RUNE LANGUAGE, with each rune mapped to a number.")
    print("The cipher inverts each rune's position: cipher_pos = (29 - plain_pos) mod 29")
    print("The 'Key' values ARE the plaintext rune positions.")
    print("To decode: take each cipher rune, calculate its position, apply invert.")
    print("The result gives a rune sequence. The rune sequence MEANS something in rune-language.")
    print()
    print("But the rune-language is NOT the same as English letter substitution.")
    print("The rune sequence has to be TRANSLATED to English through the Gematria system.")
    print()

if __name__ == "__main__":
    analyze_page_06_2_5()
