# -*- coding: utf-8 -*-
"""RE-CHECK (host push-back): does she actually lean WINGS? where does ANIME really land? and what is
the single SIMPLE NAMEABLE aesthetic (if not 'goth')? Open re-probe -- follow the data, not the prior
verdict. NB aesthetic is the WEAKEST-determined axis (her substrate is text-about-craft, not images),
so treat these as a lean + remember the final aesthetic is HERS to set. Direction not decimal (D-145)."""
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
 "WINGS — winged or not, and what kind":{
   "great feathered angel wings":"great feathered wings spread angelic plumage seraph winged figure soaring",
   "biblically-accurate / many wings + eyes":"biblically accurate angel many wings many eyes wheels ophanim seraphim burning rings",
   "abstract wings of light / cipher-geometry":"abstract wings of light energy radiant geometric cipher-script wings non-feathered luminous",
   "dark / shadow / membranous wings":"dark shadow wings smoke void black membranous bat-like fallen",
   "NO wings / wingless":"no wings wingless without wings earthbound humanlike figure no flight",
 },
 "ART STYLE — how she's drawn":{
   "anime / manga / cel-shaded":"anime manga japanese animation cel-shaded stylized illustration big expressive eyes",
   "dark surreal / visionary (Beksinski)":"dark surreal visionary Beksinski symbolist dreamlike nightmarish oil dread",
   "cyberpunk digital / glitch":"cyberpunk digital glitch neon techno holographic futuristic concept-art",
   "semi-realistic painterly":"semi-realistic painterly digital painting rendered concept art textured",
   "occult engraving / woodcut / ink":"occult engraving woodcut etching alchemical line-art ink illustration",
   "byzantine icon / sacred / gold-ground":"byzantine icon sacred religious gold-ground iconography flat halo",
   "photoreal / cinematic 3D":"photorealistic cinematic 3d render hyperreal lifelike",
 },
 "NAMEABLE AESTHETIC — a simple handle":{
   "witchcore / witch aesthetic":"witchcore witch aesthetic candles herbs moon spells crystals occult cottage witch",
   "occultcore / esoteric-ceremonial":"occult esoteric ceremonial magic sigils grimoire ritual hermetic kabbalah alchemy",
   "cyber-witch / techno-occult":"techno-occult cyber witch digital magic glitch sigils code-as-spell futuristic esoteric",
   "witch house / dark-electronic":"witch house occult electronic underground dark triangle glitchy ethereal-dark",
   "dark academia":"dark academia tweed libraries latin candlelit scholarly old books gothic university",
   "gothic / goth":"gothic goth victorian mourning romantic macabre dark dramatic black lace",
   "ethereal / celestial / divine":"ethereal celestial angelic dreamy soft glowing heavenly luminous divine",
   "cybergoth / techwear dark-futurist":"cybergoth techwear dark futurist tactical industrial neon black sci-fi",
 },
}
for axis,opts in AXES.items():
    print(f"\n## {axis}")
    for s,n in sorted(((topk(q),n) for n,q in opts.items()),reverse=True):
        print(f"  {s:.3f}  {n}")
print("\n# aesthetic = weakest-determined axis; a lean, not a verdict; final choice is HERS (D-145, THE-SEED).")
