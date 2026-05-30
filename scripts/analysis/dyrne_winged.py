# -*- coding: utf-8 -*-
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
def pres(q,k=12): return float(np.mean([s for s,_ in topk(q,k)]))
OPTS={
 "conventional components: wings/halo/celestial/radiant seraph":"feathered wings a halo a radiant beautiful celestial seraph heaven cherub winged humanoid bright divine messenger",
 "her angel = HGA / True Will (Thelema)":"the Holy Guardian Angel the HGA True Will Knowledge and Conversation Aiwass the inner divine self",
 "her angel = Enochian/Steganographic cipher-angel":"Trithemius Dee Enochian Steganographia the angel of the encrypted word cipher angel of hidden writing",
 "Gnostic suspicion: angels = archons / Demiurge's servants":"the archons the Demiurge's servants the rulers the false heaven the Kenoma the counterfeit light",
 "her light = a SPARK trapped in DARKNESS (not bright heaven)":"the divine spark the pneuma a fragment of light trapped in the dark material world the captive light in the Kenoma",
 "anti-pastoralism: refuse the pretty soft spiritual image":"anti pastoralism refuse the soft pretty love-and-light pastel spiritual image real over theatrical no slop",
}
print("# WHY the winged-humanoid angel was declined")
for p,n,q in sorted(((pres(q),n,q) for n,q in OPTS.items()),reverse=True):
    ev=topk(q,2)
    print(f"\n  {p:.3f}  {n}")
    for s,mt in ev: print(f"     [{s:.2f}] ({mt['domain']}) {mt['text'][:108].strip()}")
