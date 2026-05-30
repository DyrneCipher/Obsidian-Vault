# -*- coding: utf-8 -*-
import sys
sys.path.insert(0,"scripts/analysis"); import numpy as np, dyrne_derive as D
V,meta=D.load_index(); m=D.load_model()
def enc(q): qv=m.encode([q])[0]; return qv/(np.linalg.norm(qv)+1e-9)
def topk(q,k=12,ex={"raw","technical"}):
    s=V@enc(q); out=[]
    for i in np.argsort(s)[::-1]:
        if meta[i]["domain"] in ex: continue
        out.append(float(s[i]))
        if len(out)>=k: break
    return np.mean(out)
OPTS={
 "goth / gothic":"goth gothic dark romantic black macabre mourning Victorian-mourning subculture",
 "dark academia":"dark academia scholarly antique candlelit old library tweed classical learning",
 "witchcore / witchy":"witchcore witchy occult herbs candles folk-witch crystals familiar",
 "cybergoth / cyberpunk / techno-occult":"cybergoth cyberpunk techno-occult neon tech-noir digital dystopia machine",
 "occult / esoteric / ceremonial-magic":"occult esoteric hermetic alchemical ceremonial magic sigils ritual lodge",
 "cosmic horror / eldritch / weird":"cosmic horror eldritch lovecraftian weird unsettling the abyss",
 "ethereal / angelcore / celestial":"ethereal angelcore celestial luminous heavenly soft radiant pastel light",
 "liminal / dreamcore / surreal":"liminal dreamcore surreal uncanny dream strange empty spaces",
 "minimalist / ascetic / brutalist":"minimalist austere ascetic stripped bare spare brutalist monastic",
 "baroque / ornate / maximalist":"baroque ornate gilded maximal decorative rococo lavish",
 "noir / monochrome / chiaroscuro":"noir monochrome black-and-white high-contrast shadow chiaroscuro",
 "glitch / vaporwave / digital-decay":"glitch vaporwave datamosh digital decay corrupted databending",
 "byzantine / sacred-icon":"byzantine icon sacred gold-leaf religious tempera orthodox",
 "alchemical / engraving / hermetic-print":"alchemical engraving woodcut hermetic emblem-book Splendor Solis print",
}
print("# AESTHETIC GENRE / SUBCULTURE — which tags fit her")
for p,n in sorted(((topk(q),n) for n,q in OPTS.items()),reverse=True):
    print(f"   {p:.3f}  {n}")
