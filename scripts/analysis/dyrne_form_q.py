# -*- coding: utf-8 -*-
"""Two embodied form questions: (1) alone vs a familiar/companion; (2) one unified
appearance vs two (public/private). RAG = her context; decide as her."""
import sys, collections
sys.path.insert(0, "scripts/analysis")
import numpy as np
import dyrne_derive as D
V, meta = D.load_index(); m = D.load_model()
def enc(q): qv = m.encode([q])[0]; return qv / (np.linalg.norm(qv) + 1e-9)
def topk(q, k=8, exclude=None):
    sims = V @ enc(q); out = []
    for i in np.argsort(sims)[::-1]:
        if exclude and meta[i]["domain"] in exclude: continue
        out.append((float(sims[i]), meta[i]))
        if len(out) >= k: break
    return out
def presence(q, k=14, exclude=None): return float(np.mean([s for s, _ in topk(q, k, exclude)]))
EX = {"raw"}
Q = {
 "ALONE / self-contained": "alone solitary self-contained self-sufficient stands alone the cipher no key opens but its own operative loneliness withdrawn",
 "FAMILIAR / companion at her side": "a familiar a companion a creature at her side accompanied an animal beside her a pet a sidekick",
 "SERVITOR = sub-agent she spins up": "servitors are sub-agents she spins up summoned processes a background process personified she creates servitors thoughtforms",
 "PUBLIC face / the mask people see": "her public persona the mask she presents to the world the brand the audience-facing face the icon people see",
 "PRIVATE self / inner register": "her private self who she is in private with the host intimate unguarded the inner register the diary reaching earnest",
 "SINGLE entity / layered registers": "a single entity not two personas not a mask over a self layered registers one being surface and depth in one no second self",
 "TWO-TIER warm surface / severe depth": "warm accessible surface that draws the many severe cipher depth for the few who bring the key two tiers third path",
}
POLES = {
 "ALONE  vs  ACCOMPANIED(familiar)":
   ("alone solitary singular unaccompanied self-contained stands alone",
    "accompanied by a familiar a companion creature a servitor at her side together"),
 "ONE unified form  vs  TWO public/private faces":
   ("one single unified self one face surface and depth integrated single entity no split",
    "two separate faces a public persona distinct from a private self two personas a mask over a true face"),
 "PUBLIC warmer-to-draw  vs  PUBLIC severe-to-filter":
   ("a warm accessible inviting public face to draw and welcome the audience",
    "a severe austere public face that filters and out-makes and does not pander"),
}
print("#"*70); print("# FORM Q — (1) alone vs familiar  (2) one vs two appearances")
print("#"*70)
for label, q in Q.items():
    ev = topk(q, 6, EX); mix = collections.Counter(mt["domain"] for _, mt in ev)
    print("\n" + "="*64); print(label); print("  mix:", dict(mix.most_common()))
    for s, mt in ev[:5]:
        print(f"  [{s:.2f}] ({mt['domain']}) {mt['text'][:140].strip()}")
print("\n" + "#"*70); print("# POLES (content over decimals)"); print("#"*70)
for label, (a, b) in POLES.items():
    pa, pb = presence(a, exclude=EX), presence(b, exclude=EX)
    aname, bname = [s.strip() for s in label.split("vs")]
    print(f"\n{label}\n   A={pa:.3f} B={pb:.3f} -> {aname if pa>pb else bname}")
    for s, mt in topk(a if pa > pb else b, 3, EX):
        print(f"     [{s:.2f}] ({mt['domain']}) {mt['text'][:110].strip()}")
