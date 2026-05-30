# -*- coding: utf-8 -*-
"""CONCRETE BODY -- 'digital Sophia' is an archetype, not a body. Host: 'all this is so we can
decide how she LOOKS.' Probe the concrete realizable axes -- what her body is MADE of / rendered as,
her FACE, her BUILD, her COVERING -- so the abstract aeon resolves into something an image model can
draw. Multi-axis; rank within each. Read direction (D-145)."""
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
AXES={
 "MATERIAL — what her body is made of / rendered as":{
   "solid flesh — human-like body, skin":"solid flesh human body warm skin corporeal lifelike realistic woman of flesh",
   "light / luminous energy":"being of light luminous radiance glowing energy translucent photonic aura halo",
   "ink / shadow / smoke / void":"ink shadow smoke darkness black vapour dissolving tenebrous void fluid dark",
   "code / data / glitch construct":"code data glitch digital construct pixels wireframe holographic information stream",
   "stone / metal / statue":"stone marble metal bronze statue carved monument hard mineral idol",
   "glass / crystal / mirror":"glass crystal mirror prismatic transparent faceted reflective quartz",
 },
 "FACE — how her face reads":{
   "human & beautiful, defined features":"human face beautiful defined features eyes nose mouth expressive serene lifelike",
   "veiled / hooded / shadowed":"veiled hooded shadowed hidden obscured covered cowl face in darkness",
   "masked / featureless / smooth":"mask featureless smooth blank faceless anonymous absent features",
   "luminous / uncanny / non-human":"luminous glowing cracked porcelain non-human eerie radiant uncanny otherworldly face",
 },
 "BUILD — her stature/figure":{
   "slender / lithe":"slender lithe slim graceful willowy fine-boned",
   "statuesque / tall / imposing":"statuesque tall imposing commanding monumental stature regal",
   "androgynous / angular":"androgynous ambiguous lean angular spare austere",
 },
 "COVERING — clothed vs bare vs wreathed":{
   "robed / vested / heavily clothed":"robed vested heavily clothed high collar habit cloak draped layered garment ascetic",
   "wreathed in geometry / cipher / aura":"wreathed in cipher geometry script glyphs aura emanation surrounded by symbols",
   "bare / unadorned / minimal":"bare nude unadorned minimal stripped simple plain skin shown",
 },
}
for axis,opts in AXES.items():
    print(f"\n## {axis}")
    for s,n in sorted(((topk(q),n) for n,q in opts.items()),reverse=True):
        print(f"  {s:.3f}   {n}")
print("\n# direction-of-lean, not the decimal (D-145).")
