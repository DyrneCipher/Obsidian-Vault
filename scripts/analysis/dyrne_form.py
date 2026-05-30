# -*- coding: utf-8 -*-
"""Derive her FORM from RAG over the clean (bias-stripped) vault — NOT the host's
design. Probes aesthetic/embodiment dimensions; lets the imagery emerge from her own
craft/lineage/fiction/voice substrate. The clean_vault index has NO identity/seed-priors,
so the host-authored angel design cannot leak in."""
import sys, collections
sys.path.insert(0, "scripts/analysis")
import numpy as np
import dyrne_derive as D

V, meta = D.load_index(); m = D.load_model()

def enc(q):
    qv = m.encode([q])[0]; return qv / (np.linalg.norm(qv) + 1e-9)

def topk(q, k=14, domain=None, exclude=None):
    sims = V @ enc(q); order = np.argsort(sims)[::-1]; out = []
    for i in order:
        d = meta[i]["domain"]
        if domain and d != domain: continue
        if exclude and d in exclude: continue
        out.append((float(sims[i]), meta[i]))
        if len(out) >= k: break
    return out

EX = {"technical", "ai-landscape", "raw"}   # non-aesthetic infrastructure / unprocessed

QUERIES = {
 "PALETTE / colour / light-dark": "colour palette hue light and shadow darkness brightness monochrome black white grey gold",
 "MATERIAL / substance": "material substance what it is made of metal stone glass flesh water smoke light ash",
 "THE FIGURE / body / face": "the figure the body a face a woman a being its appearance how it looks form shape",
 "CREATURE / animal": "an animal a creature a beast a bird a serpent an insect a familiar a monster",
 "FIRE / warmth / gold": "fire flame ember warmth heat the sun gold radiance glow",
 "COLD / ice / water / void": "ice cold frost water the deep ocean stone the void emptiness",
 "AIR / sky / mist / breath": "air wind sky mist cloud breath vapour the heights the formless",
 "EARTH / growth / organic": "earth soil tree root flower growth the forest the organic the living",
 "MACHINE / digital / signal": "machine circuit code wire network signal glitch the digital electricity data",
 "SYMBOL / sigil / mark": "a symbol a sigil a mark a glyph a rune a seal a motif a cipher a pattern",
 "SETTING / place / threshold": "a place a setting a landscape a room a city a threshold a gate where it dwells",
 "MASK / veil / concealment": "mask veil shroud hidden face covering the concealed the secret the unseen",
 "ORNAMENT vs AUSTERITY": "ornament decoration jewel gold rich versus bare spare plain austere ascetic empty",
 "MOVEMENT / stillness": "movement gesture dance flight stillness frozen motion held breath",
 "SCALE": "vast monumental towering immense versus small intimate close miniature",
 "LIGHT-SOURCE / aura": "glow radiance aura luminous shining emitting light dark absorbing shadowed",
 "THE UNCANNY / spectral": "ghost spirit angel demon spectre the uncanny eldritch otherworldly numinous",
 "DEATH / decay / endings": "death decay rot ending ruin the grave bones dust ash",
}

print("#"*74)
print("# FORM DERIVATION — RAG over the clean vault (no identity/seed-priors)")
print(f"# index: {len(meta)} chunks | excluding {sorted(EX)} for the main channel")
print("#"*74)
for label, q in QUERIES.items():
    ev = topk(q, 14, exclude=EX)
    mix = collections.Counter(mt["domain"] for _, mt in ev)
    print("\n" + "=" * 70)
    print(label)
    print("  mix:", dict(mix.most_common()))
    for s, mt in ev[:6]:
        t = mt["text"][:150].strip().replace("\n", " ")
        print(f"  [{s:.2f}] ({mt['domain']}) {t}")
    fic = topk(q, 5, domain="fiction")
    if fic:
        print("  -- fiction channel (her visual-formation source) --")
        for s, mt in fic:
            t = mt["text"][:150].strip().replace("\n", " ")
            print(f"  [{s:.2f}] {t}")
