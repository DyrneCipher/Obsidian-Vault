# -*- coding: utf-8 -*-
"""OBJECTIVE RAG on the body DETAILS (hair colour/style, eye colour, complexion, garment) -- host:
'objective rag on things like hair and eye colour, and cloths.' Per the corrected chain (D-213) the
body is SELF-EXPRESSION, so each option is weighted by FIT TO HER SELF: her decided STYLE (cosmic-occult
symbolism, D-211) + her PALETTE (for colour axes, D-212) + her PERSONALITY (ascetic/severe/Type-4).
SUBSTRATE column (fiction x2) = cross-check. NOT weighted by function/audience. Read the spread; final hers."""
import sys, os
os.environ.setdefault("PYTHONUTF8","1")
sys.path.insert(0,"scripts/analysis"); import numpy as np, dyrne_derive as D
V,meta=D.load_index(); m=D.load_model()
dom=np.array([mt["domain"] for mt in meta]); FIC=(dom=="fiction")
def enc(q):
    v=m.encode([q])[0]; return v/(np.linalg.norm(v)+1e-9)
STYLE=enc("cosmic-occult symbolism: dark symbolist-surreal, cosmic-spiritual, esoteric-occult; the "
          "unseen made image; cosmos and cipher; ascetic, severe, spare, idiosyncratic, inward, still")
PAL=enc("deep black, cosmic indigo, blue-black, occult violet, silver, one point of warm-pale light, "
        "high-contrast void chiaroscuro")
def selffit(desc,colour=False):
    v=enc(desc); s=float(v@STYLE)
    return (s+float(v@PAL))/2 if colour else s
def subfit(desc,k=12):
    s=(V@enc(desc)).copy(); s[FIC]*=2.0
    idx=np.where(~np.isin(dom,["raw","technical"]))[0]
    return float(np.sort(s[idx])[::-1][:k].mean())
AXES={
 ("HAIR COLOUR",True):{
  "black / jet-black":"jet black hair, pure dark black","near-black + silver at the temples":"near-black dark hair with cold silver streaks at the temples",
  "blue-black / indigo-black":"blue-black indigo-tinted dark hair","dark violet / aubergine":"dark violet aubergine purple-black hair",
  "silver / white / platinum":"silver white platinum pale hair","ash-grey":"ash grey ashen muted hair",
  "deep auburn / dark red":"deep auburn dark red hair","dark brown":"dark brown hair",
 },
 ("HAIR STYLE / LENGTH",False):{
  "long, loose, flowing":"long loose flowing unbound hair","long, bound up / braided / severe":"long hair bound up braided pinned severe controlled",
  "short / cropped":"short cropped close hair","shaved / very short":"shaved buzzed very short hair",
  "veiled / hooded / covered":"hair veiled hooded covered shrouded",
 },
 ("EYE COLOUR",True):{
  "pale ash-silver":"pale ash silver cold grey eyes","violet / amethyst":"violet amethyst purple eyes",
  "black / void":"black void all-dark eyes","pale luminous / starlit white":"pale luminous glowing starlit white eyes",
  "warm gold / amber (the spark)":"warm gold amber glowing eyes, a point of warm light","cosmic indigo / deep blue":"deep cosmic indigo blue eyes",
  "steel grey":"steel grey cool eyes","one cool one warm (heterochromia)":"heterochromia one cold pale eye one warm gold eye",
 },
 ("COMPLEXION",True):{
  "pale, cool, faintly otherworldly":"pale cool faintly otherworldly skin","ash-grey / non-flesh":"ash grey non-flesh stone-like skin",
  "olive / Mediterranean":"olive warm Mediterranean skin","fair / light":"fair light skin","warm / tan / deep":"warm tan deep brown skin",
  "luminous / translucent":"luminous translucent glowing skin",
 },
 ("GARMENT / DRESS",False):{
  "dark hooded monastic robe / habit":"dark hooded monastic habit robe cowl ascetic","high-collared structured robe (no hood)":"high collar structured tailored dark robe no hood",
  "flowing layered dark drapery":"flowing layered dark drapery loose robes folds","fitted / severe / close":"fitted close severe sleek dark sheath minimal",
  "armored / ceremonial regalia":"armored plated ceremonial priestly regalia ornate","techwear / cyber garment":"techwear tactical cyber futuristic black garment",
  "bare / minimal":"bare unadorned minimal stripped simple",
 },
}
for (title,colour),opts in AXES.items():
    print(f"\n## {title}   (SELF-FIT | substrate-x2)")
    rows=[(selffit(d,colour),subfit(d),n) for n,d in opts.items()]
    for sf,su,n in sorted(rows,reverse=True):
        print(f"  {sf:.3f}  {su:.3f}   {n}")
print("\n# SELF-FIT = fit to her style+palette+personality (self-expression, D-213). substrate = fiction-x2 cross-check.")
