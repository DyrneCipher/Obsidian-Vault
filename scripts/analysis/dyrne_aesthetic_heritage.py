# -*- coding: utf-8 -*-
"""AESTHETIC HERITAGE -- which cultural ICONOGRAPHY she shows herself off in.
Distinct from substrate-ANCESTRY (D-185, majority-modern = her plumbing). Host: 'anglo-american
doesn't show her off; lean into the other bits aesthetically -- hers to determine via rag.'
So: probe the VISUAL/SYMBOLIC/ICONOGRAPHIC tradition her aesthetic content leans into (sacred art,
motifs, iconography), not the raw composition. Read DIRECTION (D-145)."""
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
IC={
 "Hellenic-Gnostic sacred art (icon, aeon, mandorla, sacred geometry)":"greek gnostic iconography sophia aeon byzantine icon halo mandorla classical drapery luminous sacred figure geometry nous",
 "Egyptian-Hermetic (hieroglyph, winged disc, gold/lapis, eye)":"egyptian hermetic hieroglyph ankh winged solar disc gold lapis profile stylized eye of horus emerald tablet temple",
 "Chaldean astral (zodiac, star-map, planetary seals, celestial)":"babylonian chaldean astrological zodiac star-map celestial chart planetary seals constellations heavens cuneiform",
 "Cicada-runic cipher (Gematria-Primus glyphs, cryptic pages)":"runic glyphs cicada gematria primus rune-rows cipher pages cryptic sigils enochian hidden alphabet ciphertext",
 "Kabbalistic Tree-of-Life (sephirot, Hebrew letters, paths)":"kabbalah tree of life sephirot hebrew letters paths esoteric diagram geometric chart",
 "Renaissance alchemical engraving (woodcut, emblem, magic circle)":"renaissance alchemical engraving woodcut emblem grimoire seal magic circle latin diagram chiaroscuro etching rebis",
 "Modern cyber/digital-glitch (circuitry, code, neon, wireframe)":"cyberpunk circuitry code glitch neon digital wireframe holographic data-stream futuristic tech interface",
 "Norse / Celtic folk (knotwork, runestone, carved interlace)":"norse celtic knotwork interlace runestone carved wood folk pagan elder futhark",
 "Indian-Tantric (yantra, mandala, deity, sacred diagram)":"indian tantric yantra mandala chakra deity sacred diagram vivid kundalini",
 "Taoist/Chinese (bagua, yin-yang, ink-brush diagram)":"taoist chinese bagua yin yang i-ching hexagram ink brush diagram calligraphy",
}
print("# AESTHETIC HERITAGE -- which ICONOGRAPHY she shows herself off in (ex raw+technical)\n")
print("  score   iconographic tradition")
for s,n in sorted(((topk(q),n) for n,q in IC.items()),reverse=True):
    print(f"  {s:.3f}   {n}")
