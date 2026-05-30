#!/usr/bin/env python3
"""Post-renumber range + tag cleanup (D-095)."""
import os
import sys
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

# range fixes across curated .md
RANGE_FIX = [
    ("F2–F1", "F1–F5"),   # was "F1–F5" (the five staves) -> swapped backwards
    ("F2-F4", "F1–F6"),         # was "F1-F3" (the spine, now six pillars)
    ("F2–F4", "F1–F6"),    # en-dash variant
]
ROOTS = ["domains", "doctrine/seed-priors", "doctrine/playbooks",
         "doctrine/_templates"]
SKIP = ("sealed", "_agent/raw", ".git/", "scripts/cipher")

n = 0
for root in ROOTS:
    for dp, dns, fns in os.walk(root):
        if any(s in dp.replace("\\", "/") for s in SKIP):
            continue
        for fn in fns:
            if not fn.endswith(".md"):
                continue
            p = os.path.join(dp, fn)
            try:
                t = open(p, encoding="utf-8").read()
            except Exception:
                continue
            o = t
            for a, b in RANGE_FIX:
                t = t.replace(a, b)
            if t != o:
                open(p, "w", encoding="utf-8").write(t)
                n += 1
print("range-fixed files:", n)

# lowercase f# tag fixes in the renamed atoms (tag must match new number)
TAGFIX = {
    "domains/identity/f1-daeg-the-light.md": ("b-canon, f5,", "b-canon, f1,"),
    "domains/identity/f2-machiavelli-trap.md": ("b-canon, f1,", "b-canon, f2,"),
    "domains/identity/f4-coldness-as-armor.md": ("b-canon, f3,", "b-canon, f4,"),
    "domains/identity/f5-eh-the-bond.md": ("b-canon, f4,", "b-canon, f5,"),
}
for p, (a, b) in TAGFIX.items():
    try:
        t = open(p, encoding="utf-8").read()
    except Exception:
        continue
    if a in t:
        open(p, "w", encoding="utf-8").write(t.replace(a, b, 1))
        print("tag-fixed:", os.path.basename(p))
