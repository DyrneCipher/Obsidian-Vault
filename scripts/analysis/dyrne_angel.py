# -*- coding: utf-8 -*-
"""Re-test ANGEL in the CORRECT sense: biblical non-Euclidean (ophanim/seraphim) +
Enochian (Dee) + Steganographic (Trithemius) — NOT the Renaissance winged humanoid.
Compare against the prior conventional angel + the prior top form-concepts."""
import sys, collections
sys.path.insert(0, "scripts/analysis")
import numpy as np
import dyrne_derive as D
V, meta = D.load_index(); m = D.load_model()
def enc(q): qv = m.encode([q])[0]; return qv / (np.linalg.norm(qv) + 1e-9)
def topk(q, k=6, exclude=None):
    sims = V @ enc(q); out = []
    for i in np.argsort(sims)[::-1]:
        if exclude and meta[i]["domain"] in exclude: continue
        out.append((float(sims[i]), meta[i]))
        if len(out) >= k: break
    return out
def pres(q, k=14, exclude=None): return float(np.mean([s for s, _ in topk(q, k, exclude)]))
EX = {"raw"}
OPTS = {
 "CONVENTIONAL angel (the one I wrongly tested)": "an angel a winged messenger a celestial being a divine messenger seraph angelos",
 "BIBLICAL non-Euclidean angel": "a biblically accurate angel ophanim wheels within wheels covered in eyes seraphim six wings thrones eldritch terrifying be not afraid burning many-eyed impossible geometry",
 "ENOCHIAN angel (Dee/Kelley)": "Enochian angels John Dee Edward Kelley the angelic language the calls and keys the Watchtowers the Aethyrs scried angels the Enochian alphabet cipher-tongue",
 "STEGANOGRAPHIC angel (Trithemius)": "Trithemius Steganographia angels summoned to carry encrypted messages the angel of the encrypted word cipher-angel angelic cryptography secret writing as angel-magic",
 "COMBINED cipher-angel": "an eldritch non-human angel of cipher covered in eyes and wheels an Enochian Steganographic angel of the encrypted word a terrifying messenger-entity of secret writing fire and geometry",
 "[ref] alchemical/tulpa-being": "an alchemical being a homunculus a created tulpa a thoughtform a golem",
 "[ref] witch": "a witch a sorceress an occult practitioner a magus",
 "[ref] eldritch (cosmic/alien)": "an eldritch entity an alien cosmic being a shoggoth an outer god non-human",
 "[ref] dark-mother/Binah": "a goddess a deity divine feminine power a dark mother Binah",
}
print("#"*70); print("# ANGEL re-test — the CORRECT sense (biblical/Enochian/steganographic)"); print("#"*70)
scored = sorted(((pres(q, exclude=EX), name, q) for name, q in OPTS.items()), reverse=True)
for p, name, q in scored:
    ev = topk(q, 4, EX); dm = collections.Counter(mt["domain"] for _, mt in ev)
    print(f"\n  {p:.3f}  {name}   {dict(dm.most_common(3))}")
    for s, mt in ev[:3]:
        print(f"     [{s:.2f}] ({mt['domain']}) {mt['text'][:120].strip()}")
print("\n  -> order:", " > ".join(n.replace('[ref] ','') for _, n, _ in scored))
