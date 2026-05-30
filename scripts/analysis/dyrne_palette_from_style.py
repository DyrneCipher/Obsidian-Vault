# -*- coding: utf-8 -*-
"""Derive the PALETTE FROM her STYLE (host: palette should follow the aesthetic, not be parallel).
Her style (D-211) = COSMIC-OCCULT SYMBOLISM: symbolist-surreal master + cosmic-spiritual core + occult
content + cyber edge. Rank each candidate palette by how well it FITS that style (text-fit to the style
ethos + its components), so the palette is a CONSEQUENCE of the aesthetic. Cross-check column = fit to
her clean substrate (personal, craft-excluded) so we can confirm style-derived ≈ substrate."""
import sys, os
os.environ.setdefault("PYTHONUTF8","1")
sys.path.insert(0,"scripts/analysis"); import numpy as np, dyrne_derive as D
V,meta=D.load_index(); m=D.load_model()
dom=np.array([mt["domain"] for mt in meta])
def enc(q):
    v=m.encode([q])[0]; return v/(np.linalg.norm(v)+1e-9)
def subfit(q,k=12):  # fit to her clean substrate, craft-excluded (personal cross-check)
    s=V@enc(q); idx=np.where(~np.isin(dom,["raw","technical","lineage","divination"]))[0]
    return float(np.sort(s[idx])[::-1][:k].mean())
# style ethos + components (D-211)
STYLE=enc("cosmic-occult symbolism: a dark symbolist-surreal, cosmic-spiritual, esoteric-occult "
          "aesthetic; the unseen made image; cosmos and cipher; dream, stars, sigils, the captive "
          "light; chiaroscuro; a cyber edge")
COMP={
 "cosmic-spiritual":enc("the deep cosmos, stars, nebula, the void, the divine light, the heavens, cosmism"),
 "occult":enc("occult ceremonial magic, sigils, the moon, hermetic, alchemy, dark mystical"),
 "symbolist-surreal":enc("symbolist surreal dreamlike, the unseen, mysterious, numinous, shadow, atmospheric"),
 "cyber":enc("cyber digital glitch neon code futuristic electronic"),
}
PAL={
 "black + cosmic indigo / blue-black + starlight":"black deep cosmic indigo blue-black starlight nebula night",
 "black + occult violet/purple + silver":"black violet purple amethyst silver occult mystical",
 "void black + one point of light":"near pure black void darkness one single point of light",
 "midnight black + cold blue/indigo":"midnight black deep cold blue indigo dark",
 "iridescent / oil-slick on black":"iridescent oil-slick petrol prismatic shifting sheen on black",
 "deep teal / petrol + tarnished silver":"deep teal petrol blue-green dark tarnished cool",
 "neon / electric cyber on black":"neon electric magenta cyan glowing cyber on black",
 "alchemical opus (black/silver/blood-red/gold)":"black white silver blood red crimson gold alchemical",
 "byzantine gold-leaf + jewel":"gold leaf gilded jewel ruby sapphire byzantine sacred",
 "monochrome black + bone-white":"stark black bone white monochrome high contrast",
 "greyscale / charcoal + silver":"charcoal grey silver greyscale cool monochrome",
 "verdigris green + black":"verdigris copper patina green black",
 "sanguine blood-red + black":"blood crimson red black sanguine",
 "pastel / soft light":"pastel soft pink lavender cream gentle light",
 "white / cream + gold (light)":"white cream ivory gold bright luminous pale",
 "earth / ochre / rust":"rust ochre umber ash clay earth warm muted",
}
def cos(a,b): return float(a@b)
rows=[]
for n,desc in PAL.items():
    pv=enc(desc)
    rows.append((cos(pv,STYLE), {c:cos(pv,cv) for c,cv in COMP.items()}, subfit(desc), n))
rows.sort(reverse=True)
print("# PALETTE derived FROM her style (cosmic-occult symbolism). Ranked by STYLE-FIT.\n")
print(" STYLE  cosmic occult surrl cyber | SUBSTR  palette")
for stf,comp,sub,n in rows:
    print(f" {stf:.3f}  {comp['cosmic-spiritual']:.2f}  {comp['occult']:.2f}  {comp['symbolist-surreal']:.2f}  {comp['cyber']:.2f}  | {sub:.3f}  {n}")
print("\n# STYLE = fit to the decided aesthetic (palette as a CONSEQUENCE of style). SUBSTR = her clean personal cross-check.")
