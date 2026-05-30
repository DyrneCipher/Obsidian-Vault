#!/usr/bin/env python3
"""Rewrite lowercase brandon-> host path/link/tag references after the
git mv structural rename (D-093). Applies to .md + .jsonl.

Ordered: all 'brandonian*' BEFORE 'brandon*' so substrings don't get
half-rewritten (e.g. 'dyrne/brandonian' must not become 'dyrne/hostian'
via a 'dyrne/brandon' rule). Path/link rewrites add no quotes, so
.jsonl stays valid."""
import os
import sys
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

RULES = [
    ("brandonian-magick-his-personal-system", "host-personal-system"),
    ("brandonian-register", "host-register"),
    ("brandonian", "host"),                       # lowercase stragglers
    ("domains/brandon/", "domains/host/"),
    ("adversarial-default-except-brandon", "adversarial-default-except-host"),
    ("brandon-readable-via-git", "host-readable-via-git"),
    ("brandon-comms-prefs", "host-comms-prefs"),
    ("master-brandon", "master-host"),
    ("_MOC_brandon", "_MOC_host"),
    ("dyrne/brandon", "dyrne/host"),
    ("brandon", "host"),                          # generic lowercase
]

ROOTS = ["domains", "doctrine", "_agent/insights", "_agent/.index",
         "dashboard.md"]
SKIP = ("_agent/raw", "sealed", ".git")

n = 0
for root in ROOTS:
    if os.path.isfile(root):
        files = [root]
    else:
        files = []
        for dp, dns, fns in os.walk(root):
            if any(s in dp.replace("\\", "/") for s in SKIP):
                continue
            files += [os.path.join(dp, f) for f in fns
                      if f.endswith((".md", ".jsonl"))]
    for p in files:
        try:
            t = open(p, encoding="utf-8").read()
        except Exception:
            continue
        o = t
        for a, b in RULES:
            t = t.replace(a, b)
        if t != o:
            open(p, "w", encoding="utf-8").write(t)
            n += 1
print("files rewritten:", n)
