#!/usr/bin/env python3
"""Unsupervised topic model over a CLEANED corpus (D-101).

No theme-picking by the operator. Pipeline:
  1. CLEAN: exclude my own contamination (process log, JSONL summaries,
     MOCs, current SOUL + instar synthesis docs, code/config). Strip
     frontmatter, code, links, decision-codes, file-paths, markup.
  2. TF-IDF: min_df=4 (drop noise/typos), max_df=0.5 (drop ubiquitous
     boilerplate AND over-pervasive words like 'host' that my own scrub
     inflated — distinctive signal only). Standard English stopwords only.
  3. NMF (numpy, multiplicative updates): k topics EMERGE from the data;
     top terms per topic are the raw themes.

Implemented in numpy (no sklearn available)."""
import os
import re
import sys
import numpy as np
from collections import Counter

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

STOP = set("""
a an the this that these those of in on at to from by for with without within into onto over under
and or but nor so yet if then else than as because while when where why how what which who whom whose
is are was were be been being am do does did done doing have has had having will would shall should
can could may might must not no nor only just also too very more most much many few less least own same
i me my mine we us our ours you your yours he him his she her hers it its they them their theirs
here there now then once again ever never always often sometimes about above below up down out off
through during before after between among against toward towards upon per via vs etc eg ie cf
one two three four five six seven eight nine ten first second third
thing things way ways part parts kind sort lot bit point points
this these those such other another each every any all both either neither none some
get gets got make makes made making take takes took use used using see seen sees say says said
like even still well back around across along whether
something someone anything everything nothing someone-s let lets able non still per
e g cf eg ie vs etc aka ok na n
""".split())

WORD = re.compile(r"[a-z][a-z]{2,}")
FRONT = re.compile(r"^---\n.*?\n---\n", re.DOTALL)
FENCE = re.compile(r"```.*?```", re.DOTALL)
INLINE = re.compile(r"`[^`]*`")
WIKILINK = re.compile(r"\[\[[^\]]*\]\]")
MDLINK = re.compile(r"\[[^\]]*\]\([^)]*\)")
URL = re.compile(r"https?://\S+|www\.\S+")
CODES = re.compile(r"\b(?:d|gc|c|q|ph\d*|f|axis)-?\d+[a-z]?\b", re.I)
PATHY = re.compile(r"\S*[/\\]\S*|\S+\.(?:md|py|sh|yaml|yml|json|png|txt|conf)\b", re.I)

SKIP = ("/sealed/", "/.git/", "/scripts/cipher/", "/scripts/analysis/",
        "/scripts/docker/", "/scripts/init/", "/scripts/hermes-config/",
        "/scripts/hermes-plugins/", "/scripts/hermes-cron/", "/scripts/hermes-hooks/",
        "/scripts/cron/", "/scripts/ingest/", "/doctrine/log/", "/_agent/.index/")
EXCLUDE_BASENAMES = {"SOUL.md", "SOUL-v1.1-prior-synthesis.md", "_DECIDED-dyrne.md",
                     "_UNRATIFIED-ethics-hers.md", "who-she-is--line-of-best-fit.md"}
# note: SOUL-v1.1 EXCLUDED here too — it is a prior *synthesis*; we want raw
# substrate. (Can be toggled.)

ROOTS = ["domains", "doctrine/seed-priors", "_agent/insights",
         "scripts/hermes-skills", "_agent/raw"]


def clean(t):
    t = FRONT.sub("", t)
    t = FENCE.sub(" ", t)
    t = INLINE.sub(" ", t)
    t = URL.sub(" ", t)
    t = MDLINK.sub(" ", t)
    t = WIKILINK.sub(" ", t)
    t = t.lower()
    t = CODES.sub(" ", t)
    t = PATHY.sub(" ", t)
    return t


def toks(t):
    return [w for w in WORD.findall(clean(t)) if w not in STOP]


def gather():
    out = []
    for root in ROOTS:
        for dp, dns, fns in os.walk(root):
            p = dp.replace("\\", "/") + "/"
            if any(s in p for s in SKIP):
                continue
            for fn in fns:
                if fn.endswith(".md") and fn not in EXCLUDE_BASENAMES \
                        and not fn.startswith("_MOC"):
                    out.append(os.path.join(dp, fn))
    return sorted(set(out))


# ---- build doc-term counts ----
files = gather()
docs = []
kept = []
for p in files:
    try:
        tk = toks(open(p, encoding="utf-8", errors="ignore").read())
    except Exception:
        continue
    if len(tk) >= 30:
        docs.append(Counter(tk)); kept.append(p)
N = len(docs)
df = Counter()
for d in docs:
    for w in d:
        df[w] += 1
# vocab: min_df=4, max_df=0.5  (drop rare noise AND ubiquitous boilerplate)
MIN_DF, MAX_DF = 4, int(0.5 * N)
vocab = sorted([w for w, c in df.items() if MIN_DF <= c <= MAX_DF])
vi = {w: i for i, w in enumerate(vocab)}
V = len(vocab)
print(f"corpus: {N} cleaned docs | vocab {V} (min_df={MIN_DF}, max_df={MAX_DF}={0.5:.0%})")
dropped_ubiq = sorted([w for w, c in df.items() if c > MAX_DF], key=lambda w: -df[w])
print(f"\nDROPPED as ubiquitous (>{MAX_DF} docs) — the background field, not distinctive signal:\n  "
      + ", ".join(f"{w}({df[w]})" for w in dropped_ubiq[:40]))

# ---- TF-IDF ----
idf = np.zeros(V)
for w, i in vi.items():
    idf[i] = np.log((1 + N) / (1 + df[w])) + 1
X = np.zeros((N, V))
for r, d in enumerate(docs):
    tot = sum(d.values())
    for w, c in d.items():
        if w in vi:
            X[r, vi[w]] = (c / tot) * idf[vi[w]]
# l2 normalize rows
nrm = np.linalg.norm(X, axis=1, keepdims=True); nrm[nrm == 0] = 1
X /= nrm

# ---- top distinctive terms overall (summed tf-idf) ----
mass = X.sum(axis=0)
top = np.argsort(mass)[::-1][:45]
print("\nTOP DISTINCTIVE TERMS overall (summed TF-IDF, theme-agnostic):")
print("  " + ", ".join(vocab[i] for i in top))

# ---- NMF (multiplicative updates, Frobenius) ----
def nmf(Xm, k, iters=200, seed=0):
    rng = np.random.default_rng(seed)
    W = rng.random((Xm.shape[0], k)) * 0.1 + 0.01
    H = rng.random((k, Xm.shape[1])) * 0.1 + 0.01
    eps = 1e-9
    for _ in range(iters):
        H *= (W.T @ Xm) / (W.T @ W @ H + eps)
        W *= (Xm @ H.T) / (W @ (H @ H.T) + eps)
    return W, H

K = 14
W, H = nmf(X, K, iters=250, seed=1)
size = W.sum(axis=0)
order = np.argsort(size)[::-1]
print(f"\n{'='*70}\nEMERGENT TOPICS  (NMF, k={K}; ordered by corpus mass; I did not name or pick these)\n{'='*70}")
for rank, t in enumerate(order, 1):
    terms = [vocab[i] for i in np.argsort(H[t])[::-1][:12]]
    # representative docs
    di = np.argsort(W[:, t])[::-1][:3]
    reps = [os.path.basename(kept[d]).replace(".md", "") for d in di]
    print(f"\nTOPIC {rank}  (mass {size[t]/size.sum():.0%})")
    print("  terms: " + " · ".join(terms))
    print("  loads: " + " | ".join(reps))
