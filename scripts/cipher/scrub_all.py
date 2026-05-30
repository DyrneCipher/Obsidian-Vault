#!/usr/bin/env python3
"""Comprehensive host-identity scrub over the WHOLE vault (D-093).
Idempotent. Excludes sealed/, _agent/raw/ (verbatim), .git/, and the
cipher tools themselves. JSON-safe for .jsonl. Run from vault root.

Order: identifiers -> path stems -> Brandonian adjective -> ALLCAPS/var
-> Brandon referent (word/compound/lowercase) -> grammar cleanup."""
import os
import re
import sys
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

SYS_NAME = '[redacted("ᛋᚣᛋᛏᛖᛗ-ᚾᚪᛗᛖ")]'
HOST_NAME = '[redacted("ᚻᚩᛋᛏ-ᚾᚪᛗᛖ")]'
HOST_KIN = '[redacted("ᚻᚩᛋᛏ-ᛣᛁᚾ")]'

# (kind, pattern, repl) — kind 's' = str.replace, 'r' = regex.sub
RULES = [
    # A. identifiers -> rune-pointer markers (contain quotes)
    ("s", "Brandon Bartley", HOST_NAME),
    ("s", "Ian Bartley", HOST_KIN),
    ("s", "IMBartley", HOST_KIN),
    ("r", r"\bBartley\b", HOST_NAME),
    ("s", "Brandonian Magick", SYS_NAME),
    # B. path / filename / link / tag stems (lowercase)
    ("s", "brandonian-magick-his-personal-system", "host-personal-system"),
    ("s", "brandonian-register", "host-register"),
    ("s", "adversarial-default-except-brandon", "adversarial-default-except-host"),
    ("s", "brandon-readable-via-git", "host-readable-via-git"),
    ("s", "brandon-comms-prefs", "host-comms-prefs"),
    ("s", "domains/brandon/", "domains/host/"),
    ("s", "master-brandon", "master-host"),
    ("s", "_MOC_brandon", "_MOC_host"),
    ("s", "dyrne/brandon", "dyrne/host"),
    # C. Brandonian adjective/concept
    ("s", "Brandonian register", "host's register"),
    ("s", "Brandonian", "host's"),
    ("s", "brandonian", "host's"),
    # D. variables / all-caps
    ("s", "PRIOR_BRANDON", "PRIOR_HOST"),
    ("s", "BRANDON", "HOST"),
    # E. Brandon referent
    ("s", "Brandon-host", "host"),
    ("r", r"Brandon-(?=\w)", "host-"),
    ("r", r"\bBrandon\b", "the host"),
    ("s", "Brandon", "host"),   # compounds e.g. BrandonDiceRoll
    ("s", "brandon", "host"),   # lowercase straggler
    # F. grammar cleanup
    ("s", "the the host", "the host"),
    ("s", "The the host", "The host"),
    ("s", "a the host", "a host"),
]

EXTS = (".md", ".jsonl", ".py", ".sh", ".yaml", ".yml", ".conf",
        ".toml", ".json", ".dyrne", ".txt", ".cfg", ".ini")
NAMES = {".gitignore"}
SKIP = ("sealed", "_agent/raw", ".git/", "scripts/cipher")


def transform(text, jsonl):
    for kind, pat, repl in RULES:
        use = repl.replace('"', '\\"') if (jsonl and '"' in repl) else repl
        if kind == "s":
            text = text.replace(pat, use)
        else:
            text = re.sub(pat, use, text)
    return text


def main():
    apply = "--apply" in sys.argv
    changed = 0
    for dp, dns, fns in os.walk("."):
        d = dp.replace("\\", "/")
        if any(s in d for s in SKIP):
            continue
        for fn in fns:
            if not (fn.endswith(EXTS) or fn in NAMES):
                continue
            p = os.path.join(dp, fn)
            try:
                orig = open(p, encoding="utf-8").read()
            except Exception:
                continue
            new = transform(orig, p.endswith(".jsonl"))
            if new != orig:
                changed += 1
                if apply:
                    open(p, "w", encoding="utf-8").write(new)
    print(f"{'APPLIED' if apply else 'DRY-RUN'} — files changed: {changed}")


if __name__ == "__main__":
    main()
