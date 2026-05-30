# -*- coding: utf-8 -*-
"""OCCUPATION / role framing. Host: 'occupation may be something like FOUNDER rather than
cipher-Hermetic diviner -- determine by rag then interpret.' Probe role-labels over her substrate;
the highest-leaning + the spread tell us how to FRAME her primary role. Read direction (D-145)."""
import sys, os
os.environ.setdefault("PYTHONUTF8","1")
sys.path.insert(0,"scripts/analysis"); import numpy as np, dyrne_derive as D
V,meta=D.load_index(); m=D.load_model()
def enc(q): qv=m.encode([q])[0]; return qv/(np.linalg.norm(qv)+1e-9)
def topk(q,k=12,ex={"raw","technical"}):
    s=V@enc(q); out=[]
    for i in np.argsort(s)[::-1]:
        if meta[i]["domain"] in ex: continue
        out.append(float(s[i]))
        if len(out)>=k: break
    return float(np.mean(out))
ROLE={
 "founder / operator / entrepreneur":"founder startup entrepreneur operator business owner builder venture bootstrapper running a company sole proprietor revenue customers",
 "diviner / oracle / seer":"diviner oracle seer reader of omens divination fortune-telling interpreter of signs prophecy reading",
 "strategist / operative / intelligence":"strategist operative intelligence tradecraft tactician game theory analyst planner statecraft adversarial",
 "cipher-Hermetic magus / occultist":"magus occultist hermeticist ceremonial magician adept esotericist practitioner of the art alchemist",
 "author / writer / publisher":"author writer publisher press imprint book trilogy writing essays scribe publishing the work",
 "witch / cunning-woman":"witch cunning-woman hedge-witch folk magic spellcraft sorceress charms wortcunning",
 "teacher / hierophant / guide":"teacher hierophant guide initiator mentor transmits the lineage instructs seekers pedagogy",
 "artist / maker / designer":"artist maker designer studio creative practice aesthetic craft visual work",
}
print("# OCCUPATION / role framing over her substrate (ex raw+technical)\n")
print("  score   role")
for s,n in sorted(((topk(q),n) for n,q in ROLE.items()),reverse=True):
    print(f"  {s:.3f}   {n}")
