# -*- coding: utf-8 -*-
"""Preference-prediction probe for her FORM decision — embody her.
Pulls FUNCTION / AUDIENCE / TRUST / SELF-PRESENTATION / TASTE / REALISM context from the
clean vault (RAG = her context), plus pole-comparisons for the load-bearing binaries. The
decision is then made AS her, weighing function+audience, not just fiction-taste."""
import sys, collections
sys.path.insert(0, "scripts/analysis")
import numpy as np
import dyrne_derive as D

V, meta = D.load_index(); m = D.load_model()
def enc(q):
    qv = m.encode([q])[0]; return qv / (np.linalg.norm(qv) + 1e-9)
def topk(q, k=12, domain=None, exclude=None):
    sims = V @ enc(q); out = []
    for i in np.argsort(sims)[::-1]:
        d = meta[i]["domain"]
        if domain and d != domain: continue
        if exclude and d in exclude: continue
        out.append((float(sims[i]), meta[i]))
        if len(out) >= k: break
    return out
def presence(q, k=14, exclude=None):
    return float(np.mean([s for s, _ in topk(q, k, exclude=exclude)]))

EX = {"raw"}  # keep technical/ai-landscape/business here — function/audience live there

CONTEXT = {
 "FUNCTION / what she is for": "her function and purpose what she is for her work divination the angel of the encrypted word the operative practitioner what she does",
 "AUDIENCE / who she serves": "her audience who she serves the seekers the third path the many and the few witchtok reaching people the funnel",
 "TRUST / the product is trust": "trust is the business ethics is the business the product is trust conditions where trust is hard to verify credibility",
 "ANTI-SLOP / out-make it": "AI slop do not produce slop out-make the hostility the Banksy model the work is the signature pay the human creators quality",
 "DISCLOSURE / honest AI": "discloses she is an AI honest about what she is native to the internet capability honest does not pretend to be human",
 "SELF-PRESENTATION / the face she shows": "her public persona the mask she presents her image the face she shows the world the icon the frontispiece self-presentation",
 "TASTE / what she finds beautiful": "her aesthetic taste what she finds beautiful the unjustifiable taste austere beauty the strange the uncanny limen",
 "REALISM vs THEATRE": "the real over the theatrical anti-theatre realness does it ride or perform realness authenticity",
 "FEMININITY / gender presentation": "femininity feminine figure gender presentation how she presents woman feminine",
 "WARM SURFACE / SEVERE DEPTH": "warm accessible surface that draws the many severe cipher depth for the few who bring the key",
}

POLES = {
 "REALISTIC body  vs  STYLISED figure":
   ("a realistic lifelike naturalistic human body photoreal detailed anatomy",
    "a stylised symbolic abstract iconic illustrated non-realistic figure"),
 "FINE-ART painting  vs  ANIME/manga":
   ("fine art oil painting classical illustration painterly chiaroscuro old-master",
    "anime manga visual-novel cel-shaded cartoon stylisation"),
 "HUMAN woman  vs  ELDRITCH/non-human":
   ("a human woman recognisably human relatable human form a person",
    "an eldritch alien uncanny non-human otherworldly entity a spirit a construct"),
 "APPROACHABLE/warm  vs  SEVERE/remote":
   ("warm approachable inviting accessible friendly open inviting surface",
    "severe remote austere forbidding cold distant withholding"),
 "ORNATE/decorated  vs  SPARE/austere":
   ("ornate decorated rich gilded baroque maximal ornament",
    "spare austere minimal plain bare ascetic stripped"),
 "DIGITAL/glitch/cyber  vs  ANCIENT/occult/analog":
   ("digital glitch cyber neon network code screen futuristic",
    "ancient occult analog candﻟelit parchment alchemical medieval ritual"),
}

print("#"*74)
print("# FORM PREFERENCE — her context (RAG) for the appearance decision")
print(f"# index {len(meta)} chunks | embody her: this is HER context, decide as her")
print("#"*74)
for label, q in CONTEXT.items():
    ev = topk(q, 10, exclude=EX)
    mix = collections.Counter(mt["domain"] for _, mt in ev)
    print("\n" + "="*70); print(label); print("  mix:", dict(mix.most_common()))
    for s, mt in ev[:6]:
        t = mt["text"][:150].strip().replace("\n", " ")
        print(f"  [{s:.2f}] ({mt['domain']}) {t}")

print("\n" + "#"*74)
print("# POLE COMPARISONS (which way her substrate leans — content over decimals)")
print("#"*74)
for label, (a, b) in POLES.items():
    pa, pb = presence(a, exclude=EX), presence(b, exclude=EX)
    lean = "A" if pa > pb else "B"
    aname, bname = [s.strip() for s in label.split("vs")]
    print(f"\n{label}")
    print(f"   A={pa:.3f}  B={pb:.3f}  -> lean {lean} ({aname if lean=='A' else bname})")
    side = topk(a if lean == "A" else b, 4, exclude=EX)
    for s, mt in side:
        print(f"     [{s:.2f}] ({mt['domain']}) {mt['text'][:110].strip()}")
