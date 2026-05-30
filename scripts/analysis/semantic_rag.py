#!/usr/bin/env python3
"""Domain-unchained semantic engine over the vault (D-102).

The fix for the lexical (bag-of-words) dead end: embed every passage with
a real semantic model (model2vec, torch-free static embeddings), so texts
that share MEANING/STRUCTURE cluster even with zero shared vocabulary — a
TikTok-growth note, a 48-Laws maxim, and a glamour-magick line about
appearing-weak land near each other.

Pipeline (BERTopic-shaped, numpy-only): chunk -> embed -> cosine index ->
semantic search (RAG retrieval) + k-means clustering -> surface clusters
that BRIDGE unrelated domains (the cross-work structural themes).

Commands:
  build                      embed the whole vault, save the index
  search "<query>" [k]       domain-unchained top-k retrieval
  clusters [k]               cluster; report cross-domain (bridging) themes
  mirror "<concept>" [k]     retrieve the same move across different domains
"""
import os
import re
import sys
import json
import numpy as np

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
IDX = os.path.join(HERE, "index")
MODEL = "minishlab/potion-base-32M"   # falls back to 8M
ROOTS = ["domains", "doctrine/seed-priors", "_agent/insights",
         "scripts/hermes-skills", "_agent/raw"]
SKIP = ("/sealed/", "/.git/", "/scripts/cipher/", "/scripts/analysis/",
        "/scripts/docker/", "/scripts/init/", "/scripts/hermes-config/",
        "/scripts/hermes-plugins/", "/scripts/hermes-cron/", "/scripts/hermes-hooks/",
        "/scripts/cron/", "/scripts/ingest/", "/doctrine/log/", "/_agent/.index/")
EXCLUDE = {"SOUL.md", "_DECIDED-dyrne.md", "_UNRATIFIED-ethics-hers.md",
           "who-she-is--line-of-best-fit.md"}

FRONT = re.compile(r"^---\n.*?\n---\n", re.DOTALL)
FENCE = re.compile(r"```.*?```", re.DOTALL)
WIKI = re.compile(r"\[\[([^\]|]*\|)?([^\]]*)\]\]")
MDL = re.compile(r"\[([^\]]*)\]\([^)]*\)")
URL = re.compile(r"https?://\S+")


def domain_of(path):
    p = path.replace("\\", "/")
    if "domains/" in p:
        return p.split("domains/")[1].split("/")[0]
    if "doctrine/seed-priors/" in p:
        return "seed/prior"
    if "_agent/insights/" in p:
        return "diary"
    if "hermes-skills/" in p:
        return "skills"
    if "_agent/raw/" in p:
        return "raw-ext"
    return "other"


def clean(t):
    t = FRONT.sub("", t)
    t = FENCE.sub(" ", t)
    t = URL.sub(" ", t)
    t = WIKI.sub(lambda m: m.group(2), t)
    t = MDL.sub(lambda m: m.group(1), t)
    t = re.sub(r"[>#*`_|]", " ", t)
    return t


def chunks_of(text, lo=55, hi=320):
    paras = [p.strip() for p in re.split(r"\n\s*\n", clean(text)) if p.strip()]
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
    # hard-split any over-long chunk
    fin = []
    for c in out:
        w = c.split()
        if len(w) <= hi:
            fin.append(c)
        else:
            for i in range(0, len(w), hi):
                fin.append(" ".join(w[i:i+hi]))
    return fin


def gather():
    fs = []
    for r in ROOTS:
        for dp, dns, fns in os.walk(r):
            p = dp.replace("\\", "/") + "/"
            if any(s in p for s in SKIP):
                continue
            for fn in fns:
                if fn.endswith(".md") and fn not in EXCLUDE and not fn.startswith("_MOC"):
                    fs.append(os.path.join(dp, fn))
    return sorted(set(fs))


def load_model():
    from model2vec import StaticModel
    try:
        return StaticModel.from_pretrained(MODEL)
    except Exception:
        return StaticModel.from_pretrained("minishlab/potion-base-8M")


def build():
    m = load_model()
    meta, texts = [], []
    for f in gather():
        try:
            raw = open(f, encoding="utf-8", errors="ignore").read()
        except Exception:
            continue
        for c in chunks_of(raw):
            meta.append({"file": f.replace("\\", "/"), "domain": domain_of(f), "text": c})
            texts.append(c)
    V = m.encode(texts)
    V = V / (np.linalg.norm(V, axis=1, keepdims=True) + 1e-9)
    os.makedirs(IDX, exist_ok=True)
    np.save(os.path.join(IDX, "vectors.npy"), V.astype(np.float32))
    with open(os.path.join(IDX, "meta.jsonl"), "w", encoding="utf-8") as fh:
        for r in meta:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    doms = {}
    for r in meta:
        doms[r["domain"]] = doms.get(r["domain"], 0) + 1
    print(f"built: {len(meta)} chunks from {len(gather())} files | dim {V.shape[1]}")
    print("chunks by domain:", dict(sorted(doms.items(), key=lambda x: -x[1])))


def load_index():
    V = np.load(os.path.join(IDX, "vectors.npy"))
    meta = [json.loads(l) for l in open(os.path.join(IDX, "meta.jsonl"), encoding="utf-8")]
    return V, meta


def search(query, k=8):
    V, meta = load_index()
    m = load_model()
    q = m.encode([query]); q = q / (np.linalg.norm(q) + 1e-9)
    sims = (V @ q[0])
    idx = np.argsort(sims)[::-1][:k]
    print(f"\nQUERY: {query!r}  (domain-unchained top-{k})\n")
    for i in idx:
        r = meta[i]
        print(f"  [{sims[i]:.2f}] ({r['domain']:9s}) {os.path.basename(r['file'])[:38]}")
        print(f"        {r['text'][:160].strip()}…")


def mirror(concept, k=10):
    """Show the same move across DIFFERENT domains (one hit per domain)."""
    V, meta = load_index()
    m = load_model()
    q = m.encode([concept]); q = q / (np.linalg.norm(q) + 1e-9)
    sims = V @ q[0]
    order = np.argsort(sims)[::-1]
    seen, rows = set(), []
    for i in order:
        d = meta[i]["domain"]
        if d in seen:
            continue
        seen.add(d); rows.append((sims[i], i))
        if len(rows) >= k:
            break
    print(f"\nMIRROR of {concept!r} across unrelated domains:\n")
    for s, i in rows:
        r = meta[i]
        print(f"  [{s:.2f}] ({r['domain']:9s}) {r['text'][:170].strip()}…")


def kmeans(V, k, iters=40, seed=0):
    rng = np.random.default_rng(seed)
    C = V[rng.choice(len(V), k, replace=False)].copy()
    for _ in range(iters):
        sims = V @ C.T
        a = sims.argmax(1)
        for j in range(k):
            pts = V[a == j]
            if len(pts):
                c = pts.mean(0); C[j] = c / (np.linalg.norm(c) + 1e-9)
    return a, C


def clusters(k=40):
    V, meta = load_index()
    a, C = kmeans(V, k, seed=1)
    doms = [r["domain"] for r in meta]
    rep = []
    for j in range(k):
        members = np.where(a == j)[0]
        if len(members) < 4:
            continue
        dd = {}
        for i in members:
            dd[doms[i]] = dd.get(doms[i], 0) + 1
        ndist = len(dd)
        # bridging score: many distinct domains, none dominating
        p = np.array(list(dd.values()), float); p /= p.sum()
        entropy = float(-(p * np.log(p + 1e-9)).sum())
        # central terms: most similar chunks to centroid
        sims = V[members] @ C[j]
        top = members[np.argsort(sims)[::-1][:3]]
        rep.append((ndist, entropy, len(members), dd, j, top))
    rep.sort(key=lambda x: (x[0], x[1]), reverse=True)
    print(f"\nCROSS-DOMAIN BRIDGING CLUSTERS (k={k}; ranked by #distinct-domains x balance)\n")
    for ndist, ent, sz, dd, j, top in rep[:10]:
        print(f"--- cluster {j}: {ndist} domains, {sz} chunks, entropy {ent:.2f}")
        print("    domains: " + ", ".join(f"{d}:{c}" for d, c in sorted(dd.items(), key=lambda x: -x[1])))
        for i in top:
            r = meta[i]
            print(f"      ({r['domain']:9s}) {r['text'][:140].strip()}…")
        print()


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "build"
    if cmd == "build":
        build()
    elif cmd == "search":
        search(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 8)
    elif cmd == "mirror":
        mirror(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 10)
    elif cmd == "clusters":
        clusters(int(sys.argv[2]) if len(sys.argv) > 2 else 40)
