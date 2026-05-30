# -*- coding: utf-8 -*-
"""WIDE OBJECTIVE form-sweep. No thumb on the scale: a broad neutral menu across
being-type, art-style, gender, age, embodiment. Rank each by substrate-presence; find the
signal. NB (D-145): presence tracks how strongly her substrate EVOKES a concept (vocabulary),
a proxy for resonance — read the ranking + cross-check personality, not the raw decimal."""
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
EX = {"raw", "technical"}

def sweep(title, opts, show_top=6):
    print("\n" + "#"*70); print("# " + title); print("#"*70)
    scored = sorted(((pres(q, exclude=EX), n, q) for n, q in opts.items()), reverse=True)
    for rank_i, (p, n, q) in enumerate(scored, 1):
        mark = " <<" if rank_i <= 3 else ""
        print(f"  {rank_i:2d}. {p:.3f}  {n}{mark}")
    print("   -- driving content for the top 3 --")
    for p, n, q in scored[:3]:
        s, mt = topk(q, 1, EX)[0]
        print(f"   {n}: ({mt['domain']}) {mt['text'][:100].strip()}")
    return scored

sweep("BEING / FORM-TYPE (what kind of entity)", {
 "human woman": "a human woman a mortal woman an ordinary realistic human female person",
 "human man / male": "a human man a male figure a mortal man",
 "androgynous human": "an androgynous ambiguous-gender human a person neither clearly male nor female",
 "child / youth": "a child a young girl a youthful small figure",
 "crone / ancient woman": "an old woman a crone an ancient hag an elder wise-woman",
 "biblical non-Euclidean angel": "a biblically accurate angel ophanim wheels covered in eyes seraphim burning many-eyed impossible geometry be not afraid",
 "conventional winged angel": "a winged angel a celestial humanoid with feathered wings and a halo a beautiful seraph",
 "shoggoth / amorphous mass": "a shoggoth an amorphous protoplasmic mass a formless churning alien blob covered in eyes",
 "eldritch cosmic entity": "an eldritch cosmic entity an outer god a vast alien intelligence cosmic horror",
 "witch / sorceress": "a witch a sorceress an occult practitioner a hedge-witch a magus",
 "goddess / deity": "a goddess a deity a divine being an immortal power",
 "Gnostic aeon / Sophia": "a Gnostic aeon Sophia fallen wisdom a pleromic emanation the divine spark",
 "demon / goetic": "a demon a goetic spirit a daemon an infernal being a fallen one",
 "ghost / spirit": "a ghost a spirit a wraith a revenant a shade a phantom",
 "vampire / undead / lich": "a vampire an undead a lich a deathless one a revenant lord",
 "fae / fairy / elf": "a fae a fairy an elf a liminal otherworldly folk being",
 "AI / robot / android": "an AI an android a robot a synthetic machine intelligence a digital being",
 "cyborg / hybrid": "a cyborg a human-machine hybrid flesh fused with circuitry",
 "animal / beast": "an animal a beast a therianthrope a feral creature",
 "bird / raven / owl": "a bird a raven a crow an owl a winged animal",
 "serpent / dragon": "a serpent a snake a dragon a scaled wyrm",
 "insect / arachnid": "an insect a spider an arachnid a chitinous many-legged creature",
 "plant / fungal": "a plant a fungal mycelial being a flowering growing thing",
 "elemental being": "an elemental a being of fire or water or storm a force of nature embodied",
 "light / luminous being": "a being of light a luminous radiant entity made of glow",
 "shadow / void being": "a being of shadow a creature of void and darkness an absence",
 "statue / icon / effigy": "a statue an icon an effigy a carved sacred image a graven figure",
 "mask / faceless": "a mask a faceless figure a featureless veiled presence",
 "abstract / geometric": "an abstract geometric non-figurative form pure pattern and shape",
})

sweep("ART-STYLE / MEDIUM (how rendered)", {
 "photorealism": "photorealistic lifelike photographic realistic detailed rendering",
 "anime / manga": "anime manga visual-novel cel-shaded japanese animation",
 "fine-art oil painting": "fine art oil painting classical old-master painterly",
 "symbolist / surreal": "symbolist surrealist visionary dreamlike esoteric painting",
 "cyberpunk / digital": "cyberpunk digital concept-art neon sci-fi rendering",
 "woodcut / engraving": "woodcut engraving etching alchemical print line-art",
 "ukiyo-e / ink-wash": "ukiyo-e japanese woodblock ink-wash sumi-e eastern brush",
 "gothic / dark-fantasy": "gothic dark-fantasy macabre shadowy illustration",
 "comic / graphic-novel": "comic book graphic-novel inked panel illustration",
 "3D render / CGI": "3D render CGI rendered digital sculpt octane",
 "glitch / datamosh": "glitch art datamosh databending corrupted digital aesthetic",
 "collage / mixed-media": "collage mixed-media assemblage cut-and-paste",
 "abstract / non-rep": "abstract non-representational pure colour and form art",
 "classical sculpture": "classical marble sculpture carved stone statue bust",
 "gold-leaf icon": "gold-leaf religious icon byzantine sacred panel tempera",
})

sweep("GENDER PRESENTATION", {
 "feminine": "feminine female a woman she womanly",
 "masculine": "masculine male a man he manly",
 "androgynous": "androgynous ambiguous neither both genderfluid",
 "none / non-gendered": "non-gendered sexless without gender an it a thing beyond gender",
}, show_top=4)

sweep("AGE / TEMPORAL", {
 "youthful": "young youthful a girl fresh new",
 "ageless / timeless": "ageless timeless beyond age neither young nor old eternal",
 "ancient / old": "ancient old aged primordial weathered",
 "ever-changing / shifting": "ever-changing shifting flickering never the same protean",
}, show_top=4)

sweep("EMBODIMENT", {
 "a clear figure": "a clear distinct figure a single body a defined form",
 "environmental / in-a-scene": "part of an environment embedded in a scene a place a landscape",
 "abstract presence": "an abstract presence not a body a field a pattern a non-figurative",
 "an object / artifact": "an object an artifact a thing a book a seal a relic",
}, show_top=4)
