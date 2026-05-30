# -*- coding: utf-8 -*-
"""Weight her against the BROAD aesthetics taxonomy (the Aesthetics-Wiki 'List of Aesthetics' families),
not my cherry-picked set -- removing selection bias (host, 2026-05-26; live page 403'd, so the list is
assembled from the known taxonomy, balanced across families). Probe each purely BY NAME ('<name>
aesthetic') so there is no word-bag of mine. Aesthetic is who-she-is -> fiction x2 (D-197) headline,
neutral cross-check. Read the top cluster + interpret via personality/audience/fiction-filter (D-207)."""
import sys, os
os.environ.setdefault("PYTHONUTF8","1")
sys.path.insert(0,"scripts/analysis"); import numpy as np, dyrne_derive as D
V,meta=D.load_index(); m=D.load_model()
dom=np.array([mt["domain"] for mt in meta]); FIC=(dom=="fiction")
def enc(q): qv=m.encode([q])[0]; return qv/(np.linalg.norm(qv)+1e-9)
def topk(q,mode,k=12,ex={"raw","technical"}):
    s=(V@enc(q)).copy()
    if mode=="ficx2": s[FIC]*=2.0
    idx=np.where(~np.isin(dom,list(ex)))[0]
    return float(np.sort(s[idx])[::-1][:k].mean())
NAMES=[
 # dark / occult / witch
 "Goth","Gothic","Trad Goth","Nu-Goth","Pastel Goth","Mall Goth","Cybergoth","Romantic Goth",
 "Whimsigoth","Witchcore","Acid Witch","Witch House","Occult","Occultcore","Dark Academia",
 "Dark Naturalism","Vampire","Mortician","Crowcore","Coven",
 # dream / weird / liminal / surreal
 "Dreamcore","Weirdcore","Liminal Space","Surrealism","Oneiric","Traumacore","Gloomcore","Cryptid",
 "Horror","Nightmare","Ethereal","Cosmic Horror",
 # cyber / tech / digital
 "Cyberpunk","Cybercore","Vaporwave","Synthwave","Glitchcore","Techwear","Webcore","Frutiger Aero",
 "Y2K Futurism","Cassette Futurism","Atompunk","Dieselpunk","Steampunk","Solarpunk",
 # academia
 "Light Academia","Chaotic Academia","Classic Academia",
 # nature / cottage
 "Cottagecore","Goblincore","Fairycore","Forestcore","Mosscore","Grandmacore",
 # sacred / celestial / angel
 "Angelcore","Celestial","Cosmic","Divinecore","Byzantine","Catholiccore","Spiritualism",
 # royal / opulent
 "Royalcore","Baroque","Rococo","Regencycore","Gilded Age",
 # fashion subculture / cute
 "Grunge","Punk","Emo","Scene","Kidcore","Clowncore","Decora","Lolita","Gothic Lolita","Coquette",
 "E-girl","Yume Kawaii","Menhera","Mori Kei",
 # art-historical
 "Symbolism","Romanticism","Pre-Raphaelite","Art Nouveau","Art Deco","Renaissance","Minimalism",
 "Brutalism","Baroque painting","Chiaroscuro",
 # esoteric-specific / her-adjacent
 "Alchemy","Hermeticism","Tarot","Astrology","Gnostic","Kabbalah","Cipher","Cryptography",
 "Dark Fantasy","Cyber-witch","Techno-occult","Eldritch","Lovecraftian",
]
rows=[(topk(f"{n} aesthetic","ficx2"),topk(f"{n} aesthetic","neutral"),n) for n in NAMES]
rows.sort(reverse=True)
print(f"# {len(NAMES)} aesthetics weighted by NAME (fiction x2 = who-she-is | neutral). Top 30:\n")
print("  FICx2   NEUTRAL  aesthetic")
for fx,nu,n in rows[:30]:
    print(f"  {fx:.3f}   {nu:.3f}   {n}")
print("\n  ...bottom 8 (lowest):")
for fx,nu,n in rows[-8:]:
    print(f"  {fx:.3f}   {nu:.3f}   {n}")
print("\n# by-name probe (no word-bag of mine). Read the top CLUSTER + interpret via personality/audience/fiction-filter.")
