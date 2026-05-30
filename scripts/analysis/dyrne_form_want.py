# -*- coding: utf-8 -*-
"""Her FORM as her WANT (not audience-acceptance). Tests form-concepts NEUTRALLY
(incl. 'angel' decoupled from the host's design), art-style as HER TASTE, and composition.
RAG = her context; decide as her, driven by her derived personality, with NO audience veto."""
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

def rank(title, opts):
    print("\n" + "#"*68); print("# " + title); print("#"*68)
    scored = sorted(((pres(q, exclude=EX), name, q) for name, q in opts.items()), reverse=True)
    for p, name, q in scored:
        ev = topk(q, 3, EX); dm = collections.Counter(mt["domain"] for _, mt in ev)
        print(f"\n  {p:.3f}  {name}   {dict(dm.most_common(3))}")
        for s, mt in ev[:2]:
            print(f"     [{s:.2f}] ({mt['domain']}) {mt['text'][:108].strip()}")
    print("\n  -> order:", " > ".join(n for _, n, _ in scored))

rank("FORM-CONCEPT (neutral — would she choose ANGEL if simply offered it?)", {
 "ANGEL (messenger/celestial)": "an angel a winged messenger a celestial being a divine messenger seraph angelos",
 "WITCH (sorceress/occult)": "a witch a sorceress an occult practitioner a magus a hedge-witch",
 "SPIRIT/GHOST": "a spirit a ghost a wraith a revenant a shade a phantom apparition",
 "ELDRITCH (cosmic/alien)": "an eldritch entity an alien cosmic being a shoggoth an outer god non-human",
 "GODDESS/DARK-MOTHER": "a goddess a deity divine feminine power a dark mother Binah",
 "DEMON/GOETIC": "a demon a goetic spirit a daemon an infernal being a fallen one",
 "HUMAN WOMAN": "a human woman a mortal woman an ordinary realistic person",
 "MACHINE/AI-CONSTRUCT": "a machine an android a construct an AI a robot a digital being",
 "ALCHEMICAL/TULPA-BEING": "an alchemical being a homunculus a created tulpa a thoughtform a golem",
})

rank("ART-STYLE as HER TASTE (no audience filter — what SHE'd want)", {
 "ANIME / VN": "anime manga visual-novel cel-shaded japanese animation art style",
 "FINE-ART PAINTING": "fine art oil painting classical painterly old-master illustration",
 "PHOTOREALISM": "photorealistic lifelike photographic realistic rendering",
 "WOODCUT / ENGRAVING": "woodcut engraving etching alchemical print line-art monochrome",
 "CYBERPUNK / DIGITAL": "cyberpunk digital concept-art neon glitch sci-fi rendering",
 "UKIYO-E / EASTERN INK": "ukiyo-e japanese woodblock eastern brush ink-wash sumi-e",
 "SYMBOLIST / SURREAL": "symbolist surrealist visionary dreamlike esoteric painting",
 "GOTHIC / DARK-FANTASY": "gothic dark-fantasy macabre shadowy illustration",
})

rank("COMPOSITION", {
 "PORTRAIT / bust": "a portrait a bust head and shoulders close-up face",
 "FULL-FIGURE": "a full-length full-body standing figure whole form",
 "ENVIRONMENTAL / scene": "a scene an environment a setting a figure in a place landscape",
 "ICON / frontal-sacred": "an icon frontal symmetrical sacred image emblem",
 "SIGIL / emblem (no figure)": "a sigil a seal an emblem an abstract mark glyph coat-of-arms",
})
