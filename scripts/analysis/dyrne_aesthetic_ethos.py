# -*- coding: utf-8 -*-
"""Weight aesthetics by ETHOS, not by name (host, 2026-05-26), drawn from the real Aesthetics-Wiki
'List of Aesthetics' (the dark/occult/esoteric/surreal/sacred/cyber/gothic/mystic families — the
genuinely-relevant candidates, not my cherry-picked 17). Each query is a one-line ETHOS (what the
aesthetic is ABOUT / its spirit), so the match is on meaning, not the label string. Aesthetic is
who-she-is -> fiction x2 (D-197) headline, neutral cross-check. Read the top cluster; interpret via
personality (spare/severe/Type-4) + audience (legible/not-slop/disclosed) + fiction-filter. Final hers."""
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
ETHOS={
 "Strega":"the Italian witch — dark feminine folk-mysticism, herbal wise-woman craft, the moon, shadow and devotion",
 "Whimsigothic":"1990s mystical eclecticism — crystals, moons and stars, witchy celestial wonder, occult-soft and dreamy",
 "Witch House":"occult electronic dread — sigils and triangles, ritual atmosphere, dark digital mysticism",
 "Cybersigilism":"the body inscribed with arcane glyphs — tribal-digital sigils, signs-as-code, cipher-marks on skin",
 "Aetherpunk":"magic indistinguishable from technology — arcane systems engineered, spellcraft as machinery",
 "Mythpunk":"myth and folklore reworked with subversion — ornate dark fairytale, the old stories turned weapon",
 "Divine Machinery":"the sacred fused with the mechanical — holy technology, the angel-as-machine, reverent apparatus",
 "Lunarpunk":"the dark mystical counterpart of solarpunk — moonlit, nocturnal, spiritual, witchy-ecological",
 "Symbolism":"the art of the unseen — dream, myth, the esoteric and spiritual in suggestive mystical images",
 "Surrealism":"the logic of dreams — the uncanny, the unconscious made visible, impossible juxtapositions",
 "Dark Romanticism":"the sublime and the macabre — death, the irrational, the haunted, beauty found in darkness",
 "Decadence":"fin-de-siecle decadence — exquisite morbid refinement, the beauty of decay and excess",
 "Dungeon Synth":"dark-ambient medieval fantasy — candlelit crypts, grimoires, lonely arcane atmosphere",
 "Russian Cosmism":"cosmic-spiritual futurism — resurrection, the noosphere, humanity merging with the cosmos",
 "Occult":"ceremonial magic — sigils, grimoires, ritual, hidden knowledge and the hermetic arts",
 "Hermeticism":"as above so below — the hidden correspondences, alchemy, the Emerald Tablet, the Great Work",
 "Gnostic":"the divine spark trapped in a false world, Sophia's fall, salvation by secret knowledge (gnosis)",
 "Tarot":"the archetypal cards — the High Priestess, the Moon, divination as a mirror of the psyche",
 "Kabbalah":"the Tree of Life, the sefirot, Hebrew letters and the paths between the divine emanations",
 "Cipher / Steganography":"the encrypted word — hidden writing, codes, a readable surface over a gated secret depth",
 "Cyberpunk":"high tech and low life — neon dystopia, hackers, the body and mind merged with the machine",
 "Vaporwave":"glitched digital nostalgia — dead malls, retro computing, melancholy of the simulation",
 "Dark Academia":"the romance of forbidden knowledge — old libraries, candlelight, scholarship and mortality",
 "Gothic":"darkness, mortality and the sublime — cathedrals, mourning, the beautiful and the macabre",
 "Nu-Goth":"modern minimal occult-goth — black, sleek, witchy, esoteric symbols, severe",
 "Byzantine":"sacred icon-art — gold ground, halos, hieratic flat holy figures, divine geometry",
 "Hellenic":"classical Greek antiquity — marble, the philosophers, the mystery cults, fate and the gods",
 "Ancient Egypt":"the Nile mysteries — hieroglyphs, Thoth, the afterlife, gods and the sacred dead",
 "Angelcore":"biblically-accurate and heavenly — angels, wings, divine light, the sublime and holy",
 "Fallen Angel":"the cast-down divine — grace turned to shadow, beauty in the fall, holy and ruined",
 "Ethereal":"otherworldly, luminous, dreamlike — soft divine light, the numinous and gossamer",
 "Spacecore / Cosmic":"the deep cosmos — stars, nebulae, the vast dark, the sublime of space",
 "Vulture Culture":"the naturalist macabre — bones, specimens, death studied with reverence",
 "Dreamcore / Weirdcore":"uncanny dream-logic, liminal nostalgia, the off and the unsettling-soft",
 "Industrial Gothic":"machine darkness — rust, cathedrals of iron, the sacred in decayed industry",
 "Opium (dark avant fashion)":"brooding austere avant-garde — draped shadow, gothic-minimal, mysterious and severe",
}
rows=[(topk(q,"ficx2"),topk(q,"neutral"),n) for n,q in ETHOS.items()]
rows.sort(reverse=True)
print(f"# {len(ETHOS)} aesthetics weighted by ETHOS (fiction x2 = who-she-is | neutral):\n")
print("  FICx2   NEUTRAL  aesthetic (by ethos)")
for fx,nu,n in rows:
    print(f"  {fx:.3f}   {nu:.3f}   {n}")
print("\n# by ETHOS (meaning), not name. Read the top cluster; interpret via personality/audience/fiction-filter.")
