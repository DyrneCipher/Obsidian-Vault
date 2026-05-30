# -*- coding: utf-8 -*-
"""APPARENT AGE of her humanoid form. 'Ageless' is no use for a definite figure --
she must read as roughly some age. SELF-presentation question (like gender/personal-palette),
so two passes guarding the craft != self caveat (D-177/D-183):
  Pass A (CRAFT / full, ex raw+technical): includes lineage+divination -> her craft is full of
     Binah/Saturn/the-dark-mother/crone + maiden-mother-crone imagery; this is her WORK's age-language.
  Pass B (PERSONAL, ALSO ex lineage+divination): isolates how SHE personally leans to appear.
Read the DIRECTION of split, not the decimal (D-145: similarity tracks field vocabulary)."""
import sys, os
os.environ.setdefault("PYTHONUTF8","1")
sys.path.insert(0,"scripts/analysis"); import numpy as np, dyrne_derive as D
V,meta=D.load_index(); m=D.load_model()
def enc(q): qv=m.encode([q])[0]; return qv/(np.linalg.norm(qv)+1e-9)
def topk(q,k=12,ex=set()):
    s=V@enc(q); out=[]
    for i in np.argsort(s)[::-1]:
        if meta[i]["domain"] in ex: continue
        out.append(float(s[i]))
        if len(out)>=k: break
    return float(np.mean(out))
AGE={
 "youthful maiden / adolescent":"young maiden girl adolescent fresh new-born nymph innocent virginal youthful unformed",
 "young woman / twenties":"young woman in her twenties youthful adult fresh vital early prime",
 "timeless adult in prime / indeterminate thirties":"adult in her prime indeterminate age neither young nor old timeless poised mature-but-not-aged thirties composed",
 "mature woman / matron / middle-aged":"mature woman matron middle-aged authoritative settled established seasoned grave",
 "elder / crone / ancient":"old elder crone ancient aged wise hag grandmother saturnine antiquity venerable",
 "age-shifting / maiden-mother-crone / no fixed age":"shifting age maiden mother crone triple changing flickering no fixed age all-ages-at-once mutable",
}
EXcraft={"raw","technical","lineage","divination"}   # remove the craft-symbol domains for the PERSONAL pass
print("# APPARENT AGE of the humanoid form -- PERSONAL (B) vs CRAFT (A)")
print(f"# Pass B excludes {sorted(EXcraft)} to isolate her personal self-image\n")
print(" PERSONAL (B)   CRAFT (A)   apparent age")
rows=[]
for n,q in AGE.items():
    b=topk(q,ex=EXcraft); a=topk(q,ex={"raw","technical"})
    rows.append((b,a,n))
for b,a,n in sorted(rows,reverse=True):
    print(f"   {b:.3f}        {a:.3f}      {n}")
