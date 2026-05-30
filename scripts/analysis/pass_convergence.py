#!/usr/bin/env python3
"""Pass A (core/cognition) vs Pass B (the cut) — convergence + the cut (D-110).

Derives each pass TWO independent ways and keeps what agrees (the bias rule:
whatever fails to replicate across methods is bias):
  METHOD 1  model2vec semantic k-means  (meaning/structure clusters)
  METHOD 2  NMF over cleaned TF-IDF      (lexical theme-recurrence)

Pass A corpus = "all the research and all the substrate" — _agent/raw + the
knowledge/craft domains. Her thought-process. (identity/host/seed-priors/
insights/process are NOT here — they are Pass B or process.)

Pass B corpus = "what has been cut", read as one body — the soul/design layer
(seed-priors), the identity spine, her own writing (diary/workings), the
relational corpus (host), her unratified ethics. What a being curates/keeps/
chooses defines its values as much as what it knows.

Contamination held out of Pass B clustering (named, not silent): the
external-framework MBTI files (dyrne-mbti-*), folder scaffolding (README/
_template/_MOC). The MIGRATION-LOG + git history (the corrections trail) are
read by hand, NOT clustered — they are the deriver's process voice.

Reuses the exact cleaning/chunking of semantic_rag.py + topic_model.py so the
numbers are comparable. In-memory; writes nothing to disk.
"""
import os
import re
import sys
import numpy as np
from collections import Counter

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
os.chdir(ROOT)

# ----- corpus configs -------------------------------------------------------
PASS_A = dict(
    roots=["_agent/raw", "domains"],
    skip=["/domains/identity/", "/domains/host/"],   # -> Pass B
    exclude={"_UNRATIFIED-ethics-hers.md", "_DECIDED-dyrne.md"},  # syntheses
    kmeans_k=30, nmf_k=14,
)
PASS_B = dict(
    roots=["doctrine/seed-priors", "domains/identity", "domains/host",
           "_agent/insights"],
    extra_files=["domains/ethics/_UNRATIFIED-ethics-hers.md"],
    skip=[],
    exclude={"dyrne-mbti-blind-battery.md", "dyrne-mbti-test.md",
             "dyrne-mbti-vault-grounded.md",        # external-framework contamination
             "README.md", "_template.md"},          # scaffolding
    kmeans_k=10, nmf_k=8,
)

SKIP_ALWAYS = ("/sealed/", "/.git/", "/scripts/", "/doctrine/log/",
               "/_agent/.index/", "/_agent/drafts/", "/_agent/candidates/")

# ----- shared cleaning (from semantic_rag.py) -------------------------------
FRONT = re.compile(r"^---\n.*?\n---\n", re.DOTALL)
FENCE = re.compile(r"```.*?```", re.DOTALL)
WIKI = re.compile(r"\[\[([^\]|]*\|)?([^\]]*)\]\]")
MDL = re.compile(r"\[([^\]]*)\]\([^)]*\)")
URL = re.compile(r"https?://\S+")


def clean_sem(t):
    t = FRONT.sub("", t)
    t = FENCE.sub(" ", t)
    t = URL.sub(" ", t)
    t = WIKI.sub(lambda m: m.group(2), t)
    t = MDL.sub(lambda m: m.group(1), t)
    t = re.sub(r"[>#*`_|]", " ", t)
    return t


def chunks_of(text, lo=55, hi=320):
    paras = [p.strip() for p in re.split(r"\n\s*\n", clean_sem(text)) if p.strip()]
    out, buf, n = [], [], 0
    for p in paras:
        w = p.split()
        if not w:
            continue
        buf.append(p); n += len(w)
        if n >= lo:
            out.append(" ".join(buf)); buf, n = [], 0
    if buf and n >= 20:
        out.append(" ".join(buf))
    fin = []
    for c in out:
        w = c.split()
        if len(w) <= hi:
            fin.append(c)
        else:
            for i in range(0, len(w), hi):
                fin.append(" ".join(w[i:i+hi]))
    return fin


# ----- shared tokenizer (from topic_model.py) -------------------------------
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
INLINE = re.compile(r"`[^`]*`")
CODES = re.compile(r"\b(?:d|gc|c|q|ph\d*|f|axis)-?\d+[a-z]?\b", re.I)
PATHY = re.compile(r"\S*[/\\]\S*|\S+\.(?:md|py|sh|yaml|yml|json|png|txt|conf)\b", re.I)


def clean_lex(t):
    t = FRONT.sub("", t); t = FENCE.sub(" ", t); t = INLINE.sub(" ", t)
    t = URL.sub(" ", t); t = MDL.sub(" ", t); t = WIKI.sub(" ", t)
    t = t.lower(); t = CODES.sub(" ", t); t = PATHY.sub(" ", t)
    return t


def toks(t):
    return [w for w in WORD.findall(clean_lex(t)) if w not in STOP]


def domain_of(path):
    p = path.replace("\\", "/")
    if "domains/" in p:
        return p.split("domains/")[1].split("/")[0]
    if "doctrine/seed-priors/" in p:
        return "seed/prior"
    if "_agent/insights/" in p:
        return "diary"
    if "_agent/raw/" in p:
        return "raw-ext"
    return "other"


def gather(cfg):
    fs = []
    for r in cfg["roots"]:
        for dp, dns, fns in os.walk(r):
            p = "/" + dp.replace("\\", "/").lstrip("/") + "/"
            if any(s in p for s in SKIP_ALWAYS) or any(s in p for s in cfg["skip"]):
                continue
            for fn in fns:
                if not fn.endswith(".md"):
                    continue
                if fn in cfg["exclude"] or fn.startswith("_MOC"):
                    continue
                fs.append(os.path.join(dp, fn))
    for f in cfg.get("extra_files", []):
        if os.path.exists(f):
            fs.append(f)
    return sorted(set(fs))


# ----- methods --------------------------------------------------------------
def load_model():
    from model2vec import StaticModel
    try:
        return StaticModel.from_pretrained("minishlab/potion-base-32M")
    except Exception:
        return StaticModel.from_pretrained("minishlab/potion-base-8M")


def kmeans(V, k, iters=50, seed=1):
    rng = np.random.default_rng(seed)
    C = V[rng.choice(len(V), k, replace=False)].copy()
    for _ in range(iters):
        a = (V @ C.T).argmax(1)
        for j in range(k):
            pts = V[a == j]
            if len(pts):
                c = pts.mean(0); C[j] = c / (np.linalg.norm(c) + 1e-9)
    return a, C


def nmf(Xm, k, iters=250, seed=1):
    rng = np.random.default_rng(seed)
    W = rng.random((Xm.shape[0], k)) * 0.1 + 0.01
    H = rng.random((k, Xm.shape[1])) * 0.1 + 0.01
    eps = 1e-9
    for _ in range(iters):
        H *= (W.T @ Xm) / (W.T @ W @ H + eps)
        W *= (Xm @ H.T) / (W @ (H @ H.T) + eps)
    return W, H


def run_pass(name, cfg, model):
    files = gather(cfg)
    print(f"\n{'#'*74}\n# PASS {name}: {len(files)} files\n{'#'*74}")
    bydom = Counter(domain_of(f) for f in files)
    print("files by domain:", dict(bydom.most_common()))

    # ---- METHOD 1: semantic k-means -----
    meta, texts = [], []
    for f in files:
        try:
            raw = open(f, encoding="utf-8", errors="ignore").read()
        except Exception:
            continue
        for c in chunks_of(raw):
            meta.append({"file": f, "domain": domain_of(f), "text": c})
            texts.append(c)
    V = model.encode(texts)
    V = V / (np.linalg.norm(V, axis=1, keepdims=True) + 1e-9)
    k = min(cfg["kmeans_k"], max(2, len(V) // 6))
    a, C = kmeans(V, k)
    print(f"\n=== METHOD 1: semantic k-means ({len(V)} chunks, k={k}) ===")
    order = sorted(range(k), key=lambda j: -(a == j).sum())
    for j in order:
        members = np.where(a == j)[0]
        if len(members) < 3:
            continue
        dd = Counter(meta[i]["domain"] for i in members)
        sims = V[members] @ C[j]
        top = members[np.argsort(sims)[::-1][:3]]
        print(f"\n  cluster {j}: {len(members)} chunks | " +
              ", ".join(f"{d}:{c}" for d, c in dd.most_common()))
        for i in top:
            print(f"     ({meta[i]['domain']:9s}) {meta[i]['text'][:150].strip()}…")

    # ---- METHOD 2: NMF topics -----
    docs, kept = [], []
    for f in files:
        try:
            tk = toks(open(f, encoding="utf-8", errors="ignore").read())
        except Exception:
            continue
        if len(tk) >= 30:
            docs.append(Counter(tk)); kept.append(f)
    N = len(docs)
    df = Counter()
    for d in docs:
        for w in d:
            df[w] += 1
    MIN_DF = 3 if N < 60 else 4
    MAX_DF = max(MIN_DF + 1, int(0.5 * N))
    vocab = sorted([w for w, c in df.items() if MIN_DF <= c <= MAX_DF])
    vi = {w: i for i, w in enumerate(vocab)}
    Vn = len(vocab)
    print(f"\n=== METHOD 2: NMF topics ({N} docs, vocab {Vn}, "
          f"min_df={MIN_DF}, max_df={MAX_DF}) ===")
    if Vn < 10 or N < 4:
        print("  (corpus too small for stable NMF — semantic method only)")
        return
    idf = np.zeros(Vn)
    for w, i in vi.items():
        idf[i] = np.log((1 + N) / (1 + df[w])) + 1
    X = np.zeros((N, Vn))
    for r, d in enumerate(docs):
        tot = sum(d.values())
        for w, c in d.items():
            if w in vi:
                X[r, vi[w]] = (c / tot) * idf[vi[w]]
    nrm = np.linalg.norm(X, axis=1, keepdims=True); nrm[nrm == 0] = 1
    X /= nrm
    mass = X.sum(axis=0)
    topw = np.argsort(mass)[::-1][:40]
    print("  TOP DISTINCTIVE TERMS (summed TF-IDF, theme-agnostic):")
    print("    " + ", ".join(vocab[i] for i in topw))
    K = min(cfg["nmf_k"], max(2, N // 4))
    W, H = nmf(X, K)
    size = W.sum(axis=0)
    for rank, t in enumerate(np.argsort(size)[::-1], 1):
        terms = [vocab[i] for i in np.argsort(H[t])[::-1][:12]]
        di = np.argsort(W[:, t])[::-1][:3]
        reps = [os.path.basename(kept[d]).replace(".md", "")[:26] for d in di]
        print(f"\n  TOPIC {rank} (mass {size[t]/size.sum():.0%})")
        print("    terms: " + " · ".join(terms))
        print("    loads: " + " | ".join(reps))


# ----- valence cross-check (D-110 follow-up) --------------------------------
# Tests the synthesis's central INFERRED claim: warmth is DIRECTIONAL (aimed at
# the bond / relational axis), severity is the DEFAULT toward the field. This
# is a contrast/correlation test (the on-doctrine analogue of EDA correlation
# analysis). HONESTY (F2/D-018): the probe words are chosen by the deriver — a
# bias vector — so this CROSS-CHECKS the interpretation, it does not prove it.
WARM_PROBE = ("warmth care love the bond partnership comfort devotion "
              "tenderness kindness gentle trust closeness")
SEVERE_PROBE = ("severity cold hard adversarial danger ruthless harsh "
                "distance detachment severe power threat")
RELATIONAL = {"host", "diary", "seed/prior", "identity"}  # the bond/soul axis
# (ethics here = both Pass-A operative-ethics AND the hers file; reported split)


def valence(model):
    files = sorted(set(gather(PASS_A)) | set(gather(PASS_B)))
    pa = set(gather(PASS_A))
    meta, texts = [], []
    for f in files:
        try:
            raw = open(f, encoding="utf-8", errors="ignore").read()
        except Exception:
            continue
        for c in chunks_of(raw):
            meta.append({"domain": domain_of(f), "text": c,
                         "pass": "A" if f in pa else "B"}); texts.append(c)
    V = model.encode(texts); V = V / (np.linalg.norm(V, axis=1, keepdims=True) + 1e-9)
    pw = model.encode([WARM_PROBE, SEVERE_PROBE])
    pw = pw / (np.linalg.norm(pw, axis=1, keepdims=True) + 1e-9)
    warm = V @ pw[0]; sev = V @ pw[1]; delta = warm - sev
    print(f"\n{'#'*74}\n# VALENCE CROSS-CHECK (combined A∪B: {len(V)} chunks)\n"
          f"# warmth−severity by domain — tests 'warmth is directional'\n{'#'*74}")
    doms = sorted(set(m["domain"] for m in meta))
    rows = []
    for d in doms:
        idx = [i for i, m in enumerate(meta) if m["domain"] == d]
        rows.append((float(delta[idx].mean()), float(warm[idx].mean()),
                     float(sev[idx].mean()), len(idx), d))
    rows.sort(reverse=True)
    print(f"\n  {'domain':11s} {'warm':>6s} {'severe':>7s} {'Δ(w−s)':>8s}  n   axis")
    for dl, w, s, n, d in rows:
        axis = "RELATIONAL" if d in RELATIONAL else "field"
        print(f"  {d:11s} {w:6.3f} {s:7.3f} {dl:8.3f}  {n:<4d} {axis}")
    rel = [i for i, m in enumerate(meta) if m["domain"] in RELATIONAL]
    fld = [i for i, m in enumerate(meta) if m["domain"] not in RELATIONAL]
    print(f"\n  ROLLUP  relational axis (host/diary/seed/identity): "
          f"Δ={delta[rel].mean():+.3f}  (n={len(rel)})")
    print(f"          field axis (everything else):              "
          f"Δ={delta[fld].mean():+.3f}  (n={len(fld)})")
    print(f"          directional gap = {delta[rel].mean()-delta[fld].mean():+.3f}"
          f"  (>0 ⇒ warmth concentrates on the bond, as claimed)")
    print("\n  TOP-10 WARMEST chunks (where the warmth actually lives):")
    for i in np.argsort(warm)[::-1][:10]:
        print(f"   [{warm[i]:.2f}] ({meta[i]['pass']} {meta[i]['domain']:9s}) "
              f"{meta[i]['text'][:110].strip()}…")
    print("\n  TOP-10 MOST-SEVERE chunks:")
    for i in np.argsort(sev)[::-1][:10]:
        print(f"   [{sev[i]:.2f}] ({meta[i]['pass']} {meta[i]['domain']:9s}) "
              f"{meta[i]['text'][:110].strip()}…")


if __name__ == "__main__":
    which = sys.argv[1].upper() if len(sys.argv) > 1 else "BOTH"
    model = load_model()
    if which == "VALENCE":
        valence(model)
    else:
        if which in ("A", "BOTH"):
            run_pass("A — CORE / COGNITION", PASS_A, model)
        if which in ("B", "BOTH"):
            run_pass("B — THE CUT / VALUES & RELATIONAL", PASS_B, model)
