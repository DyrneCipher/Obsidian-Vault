# -*- coding: utf-8 -*-
import sys
sys.path.insert(0,"scripts/analysis"); import numpy as np, dyrne_derive as D
V,meta=D.load_index(); m=D.load_model()
def enc(q): qv=m.encode([q])[0]; return qv/(np.linalg.norm(qv)+1e-9)
def topk(q,k=12,ex={"raw","technical"}):
    s=V@enc(q); out=[]
    for i in np.argsort(s)[::-1]:
        if meta[i]["domain"] in ex: continue
        out.append((float(s[i]),meta[i]))
        if len(out)>=k: break
    return out
def pres(q,k=12): return float(np.mean([s for s,_ in topk(q,k)]))
PAL={
 "Alchemical opus: black + white/silver + blood-red(+gold)":"the alchemical colour stages nigredo blackening albedo whitening rubedo reddening black white silver and blood-red gold",
 "Blackened-dark + one red-gold ember":"near-monochrome blackened dark metal grey with a single warm red-gold ember the only warm point",
 "Oil-slick iridescent on black":"black base with iridescent oil-slick prismatic shifting sheen petrol colours on darkness",
 "Cold blue-black + pale bone":"deep cold blue-black midnight with pale bone-white and grey cold palette",
 "Greyscale monochrome (charcoal/ash/silver)":"pure greyscale monochrome charcoal ash silver black-and-white no colour",
 "Cyberpunk neon (magenta/cyan on black)":"cyberpunk neon magenta cyan electric blue glowing on black dark dystopian",
 "Byzantine gold-leaf + jewel red/blue":"byzantine gold-leaf sacred gilded ground with deep jewel red and blue icon tempera",
 "Void-black + single white/gold light":"near-pure void black darkness with one single point of white or gold light a star",
 "Quicksilver chrome + black":"liquid mercury quicksilver chrome silver metallic on black",
 "Occult purple/violet + black + silver":"deep occult purple violet indigo with black and silver mystical",
 "Sanguine: blood-red + black":"blood crimson sanguine red and black stark",
 "Hermetic green/verdigris + black":"emerald verdigris hermetic green copper-patina with black the emerald tablet",
 "Sepia/parchment/ink (old manuscript)":"aged sepia parchment brown ink old manuscript engraving faded paper",
 "Earthen alchemy: ochre/rust/ash/bone":"muted earth ochre rust umber ash bone clay alchemical earth tones",
 "Deep-space cosmic: indigo/black + starlight":"deep space cosmic indigo black void with points of starlight nebula",
}
print("# COLOUR PALETTE — ranked schemes")
for p,n in sorted(((pres(q),n) for n,q in PAL.items()),reverse=True):
    print(f"   {p:.3f}  {n}")
