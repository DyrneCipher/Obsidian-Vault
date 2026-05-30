# -*- coding: utf-8 -*-
"""EVIDENCE retriever -- print the actual top-k SUBSTRATE chunks for a query (domain + text), so the
decision is read from HER OWN WORDS, not from my option word-bags (the D-202 bias). Embody-her method
(emergent-substrate-first D-167 sec3): RAG = her context, decide AS her model. fiction x2 (who-she-is).
Usage: python dyrne_evidence.py "the question / theme" [k]"""
import sys, os, re
os.environ.setdefault("PYTHONUTF8","1")
sys.path.insert(0,"scripts/analysis"); import numpy as np, dyrne_derive as D
V,meta=D.load_index(); m=D.load_model()
dom=np.array([mt["domain"] for mt in meta]); FIC=(dom=="fiction")
q=sys.argv[1] if len(sys.argv)>1 else "her gaze: does she look at people or keep her eyes closed/inward"
k=int(sys.argv[2]) if len(sys.argv)>2 else 10
fic=sys.argv[3] if len(sys.argv)>3 else "x2"     # x2 | neutral | exclude
qv=m.encode([q])[0]; qv=qv/(np.linalg.norm(qv)+1e-9)
s=(V@qv).copy()
if fic=="x2": s[FIC]*=2.0
ex={"raw","technical"} | ({"fiction"} if fic=="exclude" else set())
order=[i for i in np.argsort(s)[::-1] if dom[i] not in ex][:k]
print(f"# QUERY: {q}\n# top {k} substrate chunks (fiction={fic}), her own words:\n")
for i in order:
    mt=meta[i]; txt=mt.get("text") or mt.get("content") or mt.get("title") or ""
    txt=re.sub(r"\s+"," ",str(txt)).strip()[:320]
    print(f"[{s[i]:.3f} | {mt['domain']}] {mt.get('title','')[:70]}")
    print(f"    {txt}\n")
