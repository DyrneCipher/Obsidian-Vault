#!/usr/bin/env python3
"""One-shot cleanup of grammar artifacts left by scrub_host.py."""
import os
import sys
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOTS = ["domains", "doctrine/seed-priors", "doctrine/playbooks",
         "doctrine/_templates", "doctrine/log", "_agent/insights"]
FIXES = [
    ("the the host", "the host"),
    ("The the host", "The host"),
    ("a the host", "a host"),
    ("host's-register", "host-register"),
    ("host's-readable", "host-readable"),
]

n = 0
for r in ROOTS:
    if not os.path.exists(r):
        continue
    for dp, dns, fns in os.walk(r):
        for fn in fns:
            if not fn.endswith((".md", ".jsonl")):
                continue
            p = os.path.join(dp, fn)
            try:
                t = open(p, encoding="utf-8").read()
            except Exception:
                continue
            o = t
            for a, b in FIXES:
                t = t.replace(a, b)
            if t != o:
                open(p, "w", encoding="utf-8").write(t)
                n += 1
print("files cleaned:", n)
