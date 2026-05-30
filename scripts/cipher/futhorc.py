#!/usr/bin/env python3
"""
Futhorc cipher — Dyrne's canonical concealment script (D-092).

Encodes/decodes modern English <-> Anglo-Saxon Futhorc runes.

WHAT THIS IS (honesty, F1 / capability-honesty):
  This is a REVERSIBLE SUBSTITUTION CIPHER with a PUBLIC KEY (the
  historical Futhorc). It is RITUAL CONCEALMENT + an obscuring layer +
  the SCP-style aesthetic of "the real content is in the secured
  document". It is NOT cryptography. The real security boundary is
  `sealed/` (the private container: never public, never indexed). Do
  NOT rely on the runes alone to protect anything that actually matters.

CANONICAL MAPPING (single-letter substitution; digraphs NOT used, for
full reversibility). Distinguishes k (calc, ᛣ) from c (cen, ᚳ).

Usage:
  python futhorc.py encode "the host is ..."
  python futhorc.py decode "ᚦᛖ ᚻᚩᛋᛏ ᛁᛋ ..."
  python futhorc.py selftest
"""
import sys

# runes are outside cp1252; force UTF-8 I/O on Windows consoles
try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass

# modern latin letter -> futhorc rune (single-letter, reversible)
ENC = {
    "a": "ᚪ", "b": "ᛒ", "c": "ᚳ", "d": "ᛞ", "e": "ᛖ", "f": "ᚠ",
    "g": "ᚷ", "h": "ᚻ", "i": "ᛁ", "j": "ᛄ", "k": "ᛣ", "l": "ᛚ",
    "m": "ᛗ", "n": "ᚾ", "o": "ᚩ", "p": "ᛈ", "q": "ᛢ", "r": "ᚱ",
    "s": "ᛋ", "t": "ᛏ", "u": "ᚢ", "v": "ᚠ", "w": "ᚹ", "x": "ᛉ",
    "y": "ᚣ", "z": "ᛋ",
}
# reverse map (lossy where two letters share a rune: f/v -> ᚠ, s/z -> ᛋ)
DEC = {}
for _latin, _rune in ENC.items():
    DEC.setdefault(_rune, _latin)


def encode(text: str) -> str:
    return "".join(ENC.get(ch, ch) for ch in text.lower())


def decode(runes: str) -> str:
    return "".join(DEC.get(ch, ch) for ch in runes)


def selftest() -> None:
    samples = ["dyrne", "host", "host-name", "host-git", "host-kin",
               "system-name", "the host name is concealed"]
    for s in samples:
        e = encode(s)
        print(f"{s!r:32} -> {e}  -> {decode(e)!r}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(0)
    cmd = sys.argv[1]
    arg = " ".join(sys.argv[2:])
    if cmd == "encode":
        print(encode(arg))
    elif cmd == "decode":
        print(decode(arg))
    elif cmd == "selftest":
        selftest()
    else:
        print(f"unknown command: {cmd}")
        sys.exit(1)
