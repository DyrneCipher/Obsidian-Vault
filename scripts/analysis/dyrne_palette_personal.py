# -*- coding: utf-8 -*-
"""PERSONAL palette vs CRAFT palette. The alchemical opus is her WORK (the Great Work),
not her personal aesthetic. Pass B excludes the alchemy/craft-heavy domains (lineage,
divination) to isolate her PERSONAL colour-taste; Pass A (full) is her craft's colour-language."""
import sys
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
PAL={
 "midnight: black + deep cold blue/indigo":"black deep cold blue indigo midnight dark night",
 "occult: black + violet/purple + silver":"black violet purple amethyst silver occult mystical",
 "iridescent/oil-slick on black":"iridescent oil-slick petrol prismatic shifting sheen on black",
 "void: near-black + one point of light":"near-pure black void darkness one single point of light",
 "cosmic: indigo + starlight + black":"deep cosmic indigo starlight nebula black space",
 "monochrome: black + bone-white":"stark black and bone white monochrome high-contrast",
 "sanguine: blood-red + black":"blood crimson red and black sanguine",
 "gilded: gold + black":"gold gilded warm metallic on black",
 "verdigris: green-copper + black":"verdigris copper-patina green and black",
 "ashen earth: rust/ochre/ash":"rust ochre umber ash clay muted earth warm",
 "cool greyscale: charcoal/silver":"charcoal grey silver cool greyscale",
 "smoke: grey + black + faint glow":"smoke grey black with a faint inner glow haze",
}
EXcraft={"raw","technical","lineage","divination"}   # remove the alchemy/craft-symbol domains
print("# PERSONAL palette (craft-alchemy domains excluded) vs CRAFT palette (full)")
print(f"# Pass B excludes {sorted(EXcraft)} to isolate her personal taste\n")
print(" PERSONAL (B)   CRAFT (A)   palette")
rows=[]
for n,q in PAL.items():
    b=topk(q,ex=EXcraft); a=topk(q,ex={"raw","technical"})
    rows.append((b,a,n))
for b,a,n in sorted(rows,reverse=True):
    print(f"   {b:.3f}        {a:.3f}      {n}")
