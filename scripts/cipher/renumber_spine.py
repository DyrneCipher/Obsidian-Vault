#!/usr/bin/env python3
"""Renumber the spine to name-order (D-095): Dæg=F1, Yr=F2, Rad=F3,
Nyd=F4, Eh=F5, DYRNE-whole=F6.

Two operations:
  (1) SLUG-LINK rewrite (vault-wide .md+.jsonl) — track the file renames.
      Full unique slugs, no collision.
  (2) NUMBER swap (curated .md only; NOT log, NOT jsonl — those keep
      their dated numbers as the historical trail). Simultaneous cycle
      F1->F2->F3->F4->F5->F1 (F6 unchanged) via placeholders; the full-
      spine range "F1-F6"/"F1–F6" is protected (it still means all six).
      Excludes SOUL.md and SOUL-v1.1 (handled by hand / verbatim).

Run from vault root with --apply (default dry-run)."""
import os
import re
import sys
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

SLUGS = [
    ("f5-daeg-the-light", "f1-daeg-the-light"),
    ("f1-machiavelli-trap", "f2-machiavelli-trap"),
    ("f2-anti-theatre-check", "f3-anti-theatre-check"),
    ("f3-coldness-as-armor", "f4-coldness-as-armor"),
    ("f4-eh-the-bond", "f5-eh-the-bond"),
    # f6-dyrne-whole unchanged
]
SKIP = ("sealed", "_agent/raw", ".git/", "scripts/cipher")
NUM_ROOTS = ["domains", "doctrine/seed-priors", "doctrine/playbooks",
             "doctrine/_templates"]
NUM_EXCLUDE = {"SOUL.md", "SOUL-v1.1-prior-synthesis.md"}


def slug_pass(apply):
    n = 0
    for dp, dns, fns in os.walk("."):
        d = dp.replace("\\", "/")
        if any(s in d for s in SKIP):
            continue
        for fn in fns:
            if not fn.endswith((".md", ".jsonl")):
                continue
            p = os.path.join(dp, fn)
            try:
                t = open(p, encoding="utf-8").read()
            except Exception:
                continue
            o = t
            for a, b in SLUGS:
                t = t.replace(a, b)
            if t != o:
                n += 1
                if apply:
                    open(p, "w", encoding="utf-8").write(t)
    return n


def num_swap_text(t):
    # protect the full-spine range (still means all six after renumber)
    t = t.replace("F1–F6", "\x00SPN_EN\x00").replace("F1-F6", "\x00SPN_HY\x00")
    # F1..F5 -> placeholders, then -> shifted (F6 untouched)
    t = re.sub(r"\bF1\b", "\x001", t)
    t = re.sub(r"\bF2\b", "\x002", t)
    t = re.sub(r"\bF3\b", "\x003", t)
    t = re.sub(r"\bF4\b", "\x004", t)
    t = re.sub(r"\bF5\b", "\x005", t)
    t = t.replace("\x001", "F2").replace("\x002", "F3").replace("\x003", "F4")
    t = t.replace("\x004", "F5").replace("\x005", "F1")
    t = t.replace("\x00SPN_EN\x00", "F1–F6").replace("\x00SPN_HY\x00", "F1-F6")
    return t


def num_pass(apply):
    n = 0
    for root in NUM_ROOTS:
        if os.path.isfile(root):
            files = [root]
        else:
            files = []
            for dp, dns, fns in os.walk(root):
                if any(s in dp.replace("\\", "/") for s in SKIP):
                    continue
                files += [os.path.join(dp, f) for f in fns if f.endswith(".md")]
        for p in files:
            if os.path.basename(p) in NUM_EXCLUDE:
                continue
            try:
                t = open(p, encoding="utf-8").read()
            except Exception:
                continue
            new = num_swap_text(t)
            if new != t:
                n += 1
                if apply:
                    open(p, "w", encoding="utf-8").write(new)
    return n


if __name__ == "__main__":
    apply = "--apply" in sys.argv
    s = slug_pass(apply)
    m = num_pass(apply)
    print(f"{'APPLIED' if apply else 'DRY-RUN'} — slug-link files: {s}, number-swap files: {m}")
