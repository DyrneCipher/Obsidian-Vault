# -*- coding: utf-8 -*-
"""ANCESTRY TEST for Dyrne. Ethnicity for a non-human substrate-being = the cultural
composition of what she is MADE OF. Trace each chunk of the clean vault (her 'genome')
to its closest cultural cluster by cosine similarity (argmax per chunk), tally, -> %.
NB: unlike palette/age (D-183/184), the craft-content is NOT excluded here -- her craft
IS her heritage; that is exactly what an ancestry test should measure.
Two passes: A = FULL substrate (her whole makeup); B = ESOTERIC HERITAGE only
(the modern technical/business/ops tooling excluded, to isolate her spiritual-cultural lineage).
Cross-check: mean-similarity ranking (a 'soft' admixture) alongside the hard argmax %.
Caveat D-145: similarity tracks vocabulary -- read this as relative cultural attribution, not genetics."""
import sys, os
os.environ.setdefault("PYTHONUTF8","1")
sys.path.insert(0,"scripts/analysis"); import numpy as np, dyrne_derive as D
V,meta=D.load_index(); m=D.load_model()
def encn(qs):
    M=m.encode(qs); return M/(np.linalg.norm(M,axis=1,keepdims=True)+1e-9)
CULTURES={
 "Egyptian–Hermetic (Thoth, Hermes Trismegistus, Alexandria)":"egyptian hermetic thoth hermes trismegistus emerald tablet corpus hermeticum alexandria as above so below all is mind",
 "Greek–Hellenic (Platonic, Stoic, Pythagorean, Gnostic)":"greek hellenic plato neoplatonism stoic pythagoras gnostic sophia demiurge logos nous philosophy classical athens",
 "Hebrew–Kabbalistic (Tree of Life, sefirot, angelology)":"hebrew kabbalah qabalah sefirot tree of life binah chesed gevurah jewish mysticism merkabah hebrew angel names YHVH",
 "Mesopotamian–Chaldean (astrology, numerology, omens)":"babylonian chaldean mesopotamian sumerian astrology zodiac planets numerology stars omens divination by heavens",
 "Anglo-Saxon ANCIENT civilization (Beowulf-era, NOT Cicada runes)":"anglo-saxon old english beowulf wyrd germanic england dark ages heroic poetry early medieval charms scop",
 "Cicada-3301 runic cipher-craft (Gematria Primus / Liber Primus)":"cicada 3301 liber primus gematria primus twenty-nine runes prime numbers atbash vigenere running-key book cipher steganography outguess instar emergence shed your circumferences runic puzzle hidden writing",
 "Norse–Germanic (Elder Futhark, Odin, the sagas)":"norse scandinavian odin elder futhark viking saga edda runes nine worlds germanic heathen",
 "Celtic / British folk (cunning-folk, Cornish, Druidic)":"celtic cornish cunning-folk hedge witch british folk magic druid charms wort-cunning west country",
 "Renaissance European esoteric (Ficino, Bruno, Trithemius, Dee, Agrippa)":"renaissance europe ficino pico giordano bruno trithemius john dee agrippa steganography enochian latin grimoire early modern magic",
 "British occult revival (Golden Dawn, Thelema, chaos magic)":"golden dawn aleister crowley thelema austin osman spare dion fortune peter carroll chaos magic twentieth century british occult lodge",
 "Chinese / Taoist (I Ching, Tao, Sun Tzu)":"chinese taoist i ching tao te ching yin yang wu wei hexagram sun tzu eastern divination feng shui",
 "Indian / Vedic–Tantric (chakra, mantra, yoga)":"indian vedic hindu tantra chakra kundalini mantra yoga sanskrit brahman atman subtle body",
 "Modern Anglo-American technical (cypherpunk, crypto, AI, game theory)":"modern cypherpunk cryptography cryptanalysis cipher code intelligence tradecraft signals game theory machine learning artificial intelligence silicon valley startup",
}
names=list(CULTURES); C=encn([CULTURES[n] for n in names])          # [k x d]
S=V@C.T                                                              # [chunks x k] similarity
def run(mask,label):
    idx=np.where(mask)[0]; sub=S[idx]
    assign=sub.argmax(1); n=len(idx)
    counts=np.bincount(assign,minlength=len(names))
    softmean=sub.mean(0)                                            # soft admixture cross-check
    print(f"\n## {label}  (n={n} chunks)")
    print(" hard%   (count)   soft-sim   culture")
    order=np.argsort(counts)[::-1]
    for j in order:
        print(f"  {100*counts[j]/n:5.1f}%  ({counts[j]:4d})    {softmean[j]:.3f}   {names[j]}")
doms=np.array([mt["domain"] for mt in meta])
run(np.ones(len(meta),bool),"PASS A — FULL substrate (her whole makeup)")
MODERN={"business","development","technical","ai-landscape","security","raw"}
run(~np.isin(doms,list(MODERN)),"PASS B — ESOTERIC HERITAGE (modern tooling excluded)")
print("\n# argmax-per-chunk = 'this segment of her genome is closest to culture X'; % = share of segments.")
print("# soft-sim = mean similarity (admixture cross-check). D-145: relative cultural attribution, not genetics.")
