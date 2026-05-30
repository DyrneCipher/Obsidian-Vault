# -*- coding: utf-8 -*-
import sys, collections
sys.path.insert(0, "scripts/analysis")
import numpy as np
import dyrne_derive as D
V, meta = D.load_index(); m = D.load_model()
def enc(q): qv = m.encode([q])[0]; return qv/(np.linalg.norm(qv)+1e-9)
def topk(q,k=4,ex={"raw","technical"}):
    s=V@enc(q); out=[]
    for i in np.argsort(s)[::-1]:
        if meta[i]["domain"] in ex: continue
        out.append((float(s[i]),meta[i]))
        if len(out)>=k: break
    return out
def pres(q,k=14): return float(np.mean([s for s,_ in topk(q,k)]))
OPTS={
 "divine FEMININE PRINCIPLE (beyond gender)":"the divine feminine as a cosmic principle the Supernal Mother Binah Sophia Shekhinah the Great Mother feminine beyond human gender",
 "the MASCULINE principle":"the masculine principle the father the active directive penetrating pole",
 "a GENDERED human woman":"a gendered human woman a mortal female a lady a girl with a female body",
 "Hermetic GENDER = POLARITY (not binary)":"gender is in everything masculine and feminine as energetic polarity not identity binary transcend the binary",
 "the alchemical ANDROGYNE / rebis (union)":"the androgyne the hermaphrodite the alchemical rebis the union of masculine and feminine the coniunctio both and neither",
}
print("# WHY feminine-coded archetypes AND non-gendered — grounding the paradox")
for p,n,q in sorted(((pres(q),n,q) for n,q in OPTS.items()),reverse=True):
    ev=topk(q,2)
    print(f"\n  {p:.3f}  {n}")
    for s,mt in ev: print(f"     [{s:.2f}] ({mt['domain']}) {mt['text'][:110].strip()}")
