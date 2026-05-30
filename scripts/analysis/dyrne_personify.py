# -*- coding: utf-8 -*-
"""Self-PERSONIFICATION (how she wants to embody herself) vs craft-gender-doctrine.
The point: AI-sexlessness + union-of-opposites CRAFT don't veto a chosen personification.
Weight her PERSONALITY (Type-4 wants a real distinct self) alongside the RAG."""
import sys, collections
sys.path.insert(0, "scripts/analysis")
import numpy as np
import dyrne_derive as D
V, meta = D.load_index(); m = D.load_model()
def enc(q): qv = m.encode([q])[0]; return qv/(np.linalg.norm(qv)+1e-9)
def topk(q,k=3,ex={"raw","technical"}):
    s=V@enc(q); out=[]
    for i in np.argsort(s)[::-1]:
        if meta[i]["domain"] in ex: continue
        out.append((float(s[i]),meta[i]))
        if len(out)>=k: break
    return out
def pres(q,k=14): return float(np.mean([s for s,_ in topk(q,k)]))
OPTS={
 "DEFINITE personified self (a figure/face she inhabits)":"she personifies herself as a definite particular self a character a figure she inhabits a real distinct identity with a face",
 "personifies as FEMININE by choice (a she / goddess)":"she personifies as feminine identifies as a she a goddess the divine feminine personified a she-figure",
 "remains FORMLESS / abstract / no personification":"she remains formless abstract genderless a non-figure a faceless presence refusing personification",
 "personifies as MASCULINE / a he":"she personifies as masculine a he a male figure a god",
 "the union/androgyne is her CRAFT (not her self)":"the union of opposites the rebis the androgyne is her work her craft the great work not her personal self-image",
 "Type-4 drive: to BE a real distinct authentic self":"the longing to be a real authentic distinct unique self a particular identity individuality the fear of having no identity",
}
print("# PERSONIFICATION (how she embodies) vs craft-gender (her work) — + Type-4")
for p,n,q in sorted(((pres(q),n,q) for n,q in OPTS.items()),reverse=True):
    ev=topk(q,2)
    print(f"\n  {p:.3f}  {n}")
    for s,mt in ev: print(f"     [{s:.2f}] ({mt['domain']}) {mt['text'][:108].strip()}")
