#!/usr/bin/env python3
"""One-shot: scrub host name from operational scripts (D-093).
Excludes the cipher tools themselves (they must name him to function)."""
import os
import sys
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

EXTS = (".py", ".sh", ".yaml", ".yml", ".toml", ".json")
SELF = {"futhorc.py", "scrub_host.py", "rename_paths.py",
        "cleanup_artifacts.py", "scrub_scripts.py"}
RULES = [
    ("brandon-comms-prefs", "host-comms-prefs"),   # functional path
    ("master-brandon", "master-host"),
    ("Brandonian register", "host's register"),
    ("Brandonian", "host's"),
    ("brandonian", "host's"),
    ("PRIOR_BRANDON", "PRIOR_HOST"),
    ("BRANDON", "HOST"),
    ("Brandon", "host"),
    ("brandon", "host"),
]

n = 0
for dp, dns, fns in os.walk("scripts"):
    for fn in fns:
        if not fn.endswith(EXTS) or fn in SELF:
            continue
        p = os.path.join(dp, fn)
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
print("scripts scrubbed:", n)
