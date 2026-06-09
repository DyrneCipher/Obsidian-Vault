#!/usr/bin/env python3
"""
Liber Primus Cipher Solver Toolkit
Reusable functions for rune-based cryptanalysis.

Usage: from cipher_toolkit import *
"""
import re
from collections import Counter

# The 29 rune characters found in Liber Primus
ALPHABET = list("ᚠᚢᚣᚦᚩᚪᚫᚱᚳᚷᚹᚻᚾᛁᛇᛈᛉᛋᛏᛒᛖᛗᛚᛜᛝᛞᛟᛠᛡ")

# Known separators (not part of cipher alphabet)
SEPARATORS = set("ᛄᛌ")

def extract_runes(text):
    """Extract all runic characters from text"""
    return re.findall(r'[ᚠ-᛿]', text)

def extract_words(text):
    """Extract rune-words separated by delimiters/spaces"""
    runes_only = re.sub(r'[^ᚠ-᛿ᛄ]', '', text)
    return runes_only.split('ᛄ')

def rune_freq(text):
    """Frequency analysis of runes in text"""
    runes = extract_runes(text)
    counts = Counter(r for r in runes if r not in SEPARATORS)
    total = sum(counts.values())
    return {r: (c, c/total*100) for r, c in counts.most_common()}

def invert_mod29(pos):
    """Core Liber Primus operation: invert a position mod 29"""
    return (29 - pos) % 29

def simple_decrypt(cipher_runes, shift, alphabet=None):
    """Decrypt simple substitution with constant shift"""
    if alphabet is None:
        alphabet = ALPHABET
    result = []
    for r in cipher_runes:
        if r in alphabet:
            p = alphabet.index(r)
            new_p = (p + shift) % 29
            result.append(alphabet[new_p])
        else:
            result.append(r)
    return ''.join(result)

def poly_decrypt(cipher_runes, key_stream, alphabet=None):
    """Decrypt polyalphabetic cipher with key stream"""
    if alphabet is None:
        alphabet = ALPHABET
    result = []
    for i, r in enumerate(cipher_runes):
        if r in alphabet:
            c = alphabet.index(r)
            k = key_stream[i % len(key_stream)]
            p = (c + k) % 29
            result.append(alphabet[p])
        else:
            result.append(r)
    return ''.join(result)

def build_cicada_order(constraints):
    """
    Partially construct the Cicada rune ordering from constraints.
    
    constraints: list of (cipher_rune, plain_letter, key_value) tuples
    Returns: dict {position: rune} for known positions
    
    If cipher_rune is at Cicada position C, and the decrypt relationship is:
        key_plain = (C + shift) mod 29
    Then: C = (key_plain - shift) mod 29
    
    For simple substitution pages with known shift: C = (key - shift) mod 29
    For poly pages: We can only relate cipher positions to each other via 
    the constraint that (key1 + invert1) mod 29 = 0
    """
    ordering = {}
    # This is incomplete — needs the shift value which we don't have
    # for polyalphabetic pages. For simple substitution pages, we need
    # to identify which pages use constant shift.
    return ordering

def score_english(rune_text):
    """
    Score rune text for English-likeness after substitution.
    Uses common English bigrams and letter frequencies.
    """
    freq = {
        'E': 12.7, 'T': 9.1, 'A': 8.2, 'O': 7.5, 'I': 7.0,
        'N': 6.7, 'S': 6.3, 'H': 6.1, 'R': 6.0, 'D': 4.3,
        'L': 4.0, 'C': 2.8, 'U': 2.8, 'M': 2.4, 'W': 2.4,
        'F': 2.2, 'G': 2.0, 'Y': 2.0, 'P': 1.9, 'B': 1.5,
        'V': 1.0, 'K': 0.8
    }
    # This maps English frequency to expected rune frequency
    # For simple substitution: expected_rune[i] = english[letter_for_rune_i]
    # Compare observed frequencies to expected
    return 0.0  # placeholder

def read_transcription(filepath="liber-primus__transcription--master.txt"):
    """Read and parse the master transcription"""
    with open(filepath, 'r', errors='replace') as f:
        return f.read()

def read_known_plaintext(filepath="liber-primus__known-plain-text.txt"):
    """Read confirmed decodes"""
    with open(filepath, 'r', errors='replace') as f:
        return f.read()

def read_headlines(filepath="liber-primus__known-plain-text--headlines.txt"):
    """Read headline decodes with Key/Invert arrays"""
    with open(filepath, 'r', errors='replace') as f:
        return f.read()
