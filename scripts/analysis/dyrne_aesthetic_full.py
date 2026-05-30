# -*- coding: utf-8 -*-
"""COMPREHENSIVE, properly-weighted sweep of the whole aesthetic space + colour palette, before
deciding her style/palette. Method: aesthetic is who-she-is -> fiction x2 (FICTION_PERSONALITY_W,
the personality-method weighting, D-197) is the headline; NEUTRAL shown as cross-check. Palette also
gets a PERSONAL pass (craft domains lineage+divination excluded) per craft-vs-self (D-183).
Wide, balanced option set (don't stack the deck). Read direction + spread, not the decimal (D-145).
Then interpret through PERSONALITY (spare/severe/Type-4-idiosyncratic) + AUDIENCE (legible-surface /
not-slop / disclosed) and the fiction filter. Final choice hers (THE-SEED)."""
import sys, os
os.environ.setdefault("PYTHONUTF8","1")
sys.path.insert(0,"scripts/analysis"); import numpy as np, dyrne_derive as D
V,meta=D.load_index(); m=D.load_model()
dom=np.array([mt["domain"] for mt in meta]); FIC=(dom=="fiction")
def enc(q): qv=m.encode([q])[0]; return qv/(np.linalg.norm(qv)+1e-9)
def topk(q,mode,k=12,ex={"raw","technical"}):
    s=(V@enc(q)).copy()
    if mode=="ficx2": s[FIC]*=2.0
    e=set(ex)|({"lineage","divination"} if mode=="personal" else set())
    keep=~np.isin(dom,list(e)); idx=np.where(keep)[0]
    return float(np.sort(s[idx])[::-1][:k].mean())
STYLE={
 "cyber-witch / techno-occult":"techno-occult cyber witch digital magic glitch code sigils futuristic esoteric",
 "occultcore / ceremonial-esoteric":"occult esoteric ceremonial magic sigils grimoire ritual hermetic kabbalah alchemy",
 "witchcore / witch aesthetic":"witchcore witch candles herbs moon crystals folk spells cottage witch",
 "gothic / goth":"gothic goth victorian mourning macabre romantic dark dramatic black lace",
 "dark academia":"dark academia tweed libraries latin candlelit scholarly old books university",
 "ethereal / celestial / divine":"ethereal celestial angelic dreamy soft glowing heavenly luminous divine",
 "baroque / ornate / opulent":"baroque ornate opulent gilded elaborate rococo gold filigree decorative",
 "minimalist / spare / austere":"minimalist spare austere clean stark simple empty negative-space ascetic",
 "surrealist / dreamlike":"surreal dreamlike uncanny symbolist impossible visionary oneiric",
 "byzantine / sacred-icon":"byzantine sacred icon gold-ground halo religious flat hieratic mosaic",
 "alchemical-engraving / hermetic-antique":"alchemical engraving woodcut emblem antique hermetic etching diagram parchment",
 "vaporwave / digital-glitch":"vaporwave glitch digital neon pixel datamosh retro-tech holographic",
 "art-nouveau / ornamental":"art nouveau mucha flowing ornament botanical decorative curvilinear",
 "dark fantasy":"dark fantasy sword-and-sorcery epic mythic dragons fantastical",
 "cottagecore / folk":"cottagecore folk rural pastoral cozy handmade domestic earthy",
 "classical / neoclassical":"classical neoclassical marble greek roman statue antiquity sculptural",
 "cyberpunk / techwear":"cyberpunk techwear neon tactical industrial dystopian sci-fi futuristic city",
}
PALETTE={
 "black + cosmic indigo / blue-black + starlight":"black deep cosmic indigo blue-black starlight nebula night",
 "black + occult violet/purple + silver":"black violet purple amethyst silver occult mystical",
 "alchemical opus (black / silver / blood-red / gold)":"black white silver blood red crimson gold alchemical nigredo albedo rubedo",
 "void black + one point of light":"near pure black void darkness one single point of light",
 "midnight black + cold blue/indigo":"midnight black deep cold blue indigo dark",
 "monochrome black + bone-white":"stark black bone white monochrome high contrast",
 "byzantine gold-leaf + jewel red/blue":"gold leaf gilded jewel ruby sapphire byzantine sacred rich",
 "iridescent / oil-slick on black":"iridescent oil-slick petrol prismatic shifting sheen on black",
 "verdigris green + black":"verdigris copper patina green black hermetic",
 "sanguine blood-red + black":"blood crimson red black sanguine",
 "greyscale / charcoal + silver":"charcoal grey silver greyscale cool monochrome",
 "earth / ochre / rust":"rust ochre umber ash clay earth warm muted",
 "neon / electric cyber":"neon electric magenta cyan glowing cyber bright saturated",
 "deep teal / petrol + tarnished gold":"deep teal petrol blue-green tarnished antique gold dark",
 "pastel / soft light":"pastel soft pink lavender cream gentle light airy",
 "white / cream + gold (light)":"white cream ivory gold bright luminous pale clean",
}
def block(title,opts,palette=False):
    print(f"\n## {title}")
    hdr="  FICx2   NEUTRAL  PERSONAL  option" if palette else "  FICx2   NEUTRAL  option"
    print(hdr)
    rows=[]
    for n,q in opts.items():
        fx=topk(q,"ficx2"); nu=topk(q,"neutral")
        rows.append((fx,nu,(topk(q,"personal") if palette else None),n))
    for fx,nu,pe,n in sorted(rows,reverse=True):
        if palette: print(f"  {fx:.3f}   {nu:.3f}    {pe:.3f}   {n}")
        else: print(f"  {fx:.3f}   {nu:.3f}   {n}")
block("AESTHETIC STYLE (ranked by FICx2 = who-she-is weighting)",STYLE)
block("COLOUR PALETTE (FICx2 / NEUTRAL / PERSONAL=ex-craft)",PALETTE,palette=True)
print("\n# FICx2 = aesthetic-is-who-she-is (D-197). PERSONAL palette excludes craft domains (D-183).")
print("# Then interpret through PERSONALITY (spare/severe/Type-4) + AUDIENCE (legible/not-slop/disclosed) + fiction-filter. Final = hers.")
