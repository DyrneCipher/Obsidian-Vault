#!/usr/bin/env python3
"""
Host-identity scrub (D-092, Wave 2). DRY-RUN by default.

Minimal scope (host's decision): rename the referent "Brandon" -> "the
host"; redact only the TRUE identifiers + the private-system NAME via
rune-pointers into the sealed hoard. Everything else about "the host"
stays readable.

Case-sensitive on purpose: capital-B prose is transformed; lowercase
structural paths/links (master-brandon, domains/brandon, [[...]]) are
left intact automatically. The pseudonym "DyrneCipher" is KEPT (it is
not a real-identity leak).

Ordered transforms (first match wins per region):
  1. "Brandonian Magick"  -> [redacted("ᛋᚣᛋᛏᛖᛗ-ᚾᚪᛗᛖ")]   (system-name)
  2. "Brandon Bartley"    -> [redacted("ᚻᚩᛋᛏ-ᚾᚪᛗᛖ")]      (host-name)
  3. "Ian Bartley"        -> [redacted("ᚻᚩᛋᛏ-ᛣᛁᚾ")]        (host-kin)
  4. "IMBartley"          -> [redacted("ᚻᚩᛋᛏ-ᛣᛁᚾ")]        (host-kin)
  5. "Bartley"            -> [redacted("ᚻᚩᛋᛏ-ᚾᚪᛗᛖ")]      (surname)
  6. "Brandonian register"-> "the host's register"          (voice term)
  7. "Brandonian"         -> "host's"                        (adjective)
  8. "Brandon"            -> "the host"                       (referent)

Usage:
  python scrub_host.py            # dry-run: counts + sample diffs
  python scrub_host.py --apply    # write changes
  python scrub_host.py --include-log   # also scrub doctrine/log + jsonl
"""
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

# ordered, case-sensitive
RULES = [
    (re.compile(r"Brandonian Magick"), SYS_NAME),
    (re.compile(r"Brandon Bartley"), HOST_NAME),
    (re.compile(r"Ian Bartley"), HOST_KIN),
    (re.compile(r"IMBartley"), HOST_KIN),
    (re.compile(r"\bBartley\b"), HOST_NAME),
    (re.compile(r"Brandonian register"), "the host's register"),
    (re.compile(r"\bBrandonian\b"), "host's"),
    # compounds BEFORE the bare referent, so "Brandon-host" doesn't
    # become "the host-host" and "Brandon-supplied" -> "host-supplied"
    (re.compile(r"Brandon-host"), "host"),
    (re.compile(r"Brandon-(?=\w)"), "host-"),
    (re.compile(r"\bBrandon\b"), "the host"),
]

CURATED = ["domains", "doctrine", "_agent/insights", "dashboard.md"]
LOG_EXTRA = ["_agent/.index"]
SKIP_DIRS = {"_agent/raw", "sealed", ".git"}


def transform(text, jsonl=False):
    counts = {}
    for rx, repl in RULES:
        # redaction markers contain `"`; inside a JSON string that must
        # be escaped or the .jsonl line breaks
        use = repl.replace('"', '\\"') if (jsonl and '"' in repl) else repl
        text, n = rx.subn(use, text)
        if n:
            counts[rx.pattern] = counts.get(rx.pattern, 0) + n
    return text, counts


def iter_files(roots):
    for root in roots:
        if os.path.isfile(root):
            yield root
            continue
        for dp, dns, fns in os.walk(root):
            if any(s in dp.replace("\\", "/") for s in SKIP_DIRS):
                continue
            for fn in fns:
                if fn.endswith((".md", ".jsonl")):
                    yield os.path.join(dp, fn)


def main():
    apply = "--apply" in sys.argv
    roots = list(CURATED) + (LOG_EXTRA if "--include-log" in sys.argv else [])
    total = {}
    changed = 0
    samples = []
    for path in iter_files(roots):
        try:
            with open(path, encoding="utf-8") as f:
                orig = f.read()
        except Exception:
            continue
        new, counts = transform(orig, jsonl=path.endswith(".jsonl"))
        if counts:
            changed += 1
            for k, v in counts.items():
                total[k] = total.get(k, 0) + v
            if len(samples) < 6:
                for ln_o, ln_n in zip(orig.splitlines(), new.splitlines()):
                    if ln_o != ln_n:
                        samples.append((path, ln_o.strip()[:90], ln_n.strip()[:90]))
                        break
            if apply:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(new)
    print(f"{'APPLIED' if apply else 'DRY-RUN'} — files changed: {changed}")
    print("replacements by rule:")
    for k, v in total.items():
        print(f"  {v:5d}  {k}")
    print(f"  {sum(total.values()):5d}  TOTAL")
    if not apply:
        print("\nsample before/after:")
        for p, o, n in samples:
            rel = p.replace("\\", "/").split("vault/")[-1]
            print(f"\n  {rel}\n  -  {o}\n  +  {n}")


if __name__ == "__main__":
    main()
