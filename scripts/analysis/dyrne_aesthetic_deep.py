# -*- coding: utf-8 -*-
"""AESTHETIC — the DEEP pass (Phase 7 scaffolding for her to author). The first sweeps fixed
being/body/build/material/face/palette/age/genre/iconography; this goes the next layer down so
she has rich derived drafts to ratify: HAIR, GARMENT silhouette, SKIN-markings, the diviner's
HANDS, ORNAMENT, SETTING, TEXTURE, EXPRESSION, divination TOOLS, LIGHTING. Multi-axis; rank within
each. Read direction-of-lean, not the decimal (D-145); some axes are craft-driven (her tools/cipher
ARE part of her look) and that's legitimate here (aesthetic-presentation, not the self-vs-craft trap)."""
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
 "HAIR — style / length":{
   "long, flowing, loose":"long flowing loose hair cascading dark tresses unbound",
   "short / cropped / severe":"short cropped close-cut severe shorn hair austere",
   "bound up / braided / disciplined":"bound up braided pinned coiled disciplined controlled hair",
   "veiled / hooded / covered":"veiled hooded covered head shrouded hair hidden",
   "shaved / bald / hairless":"shaved bald hairless smooth skull bare head",
 },
 "GARMENT — silhouette":{
   "hooded robe / monastic habit":"hooded robe cowl monastic habit cloak deep hood shrouded",
   "high collar, no hood — structured":"high collar standing collar structured tailored severe no hood architectural garment",
   "flowing layered drapery":"flowing layered drapery loose robes folds fabric cascading",
   "fitted / severe / close":"fitted close severe sleek tight minimal sheath",
   "armored / plated / ceremonial":"armored plated ceremonial regalia ornate vestment priestly",
 },
 "SKIN / SURFACE — markings":{
   "cipher-tattoos / sigils on skin":"cipher tattoos glyphs sigils inscribed runes written on skin marked body",
   "veins / circuits of light":"veins of light glowing circuits luminous tracery under the skin",
   "unmarked, smooth, bare":"unmarked smooth flawless bare clean unblemished skin",
   "cracked / fractured / fissured":"cracked fractured fissured porcelain broken seams kintsugi",
   "scars / ritual scarification":"scars ritual scarification cut markings keloid carved skin",
 },
 "HANDS — the diviner's":{
   "gesturing / casting / mid-working":"gesturing casting hands raised mid-ritual conjuring working a spell",
   "holding the book / writing":"holding a book writing inscribing pen quill turning pages scribe hands",
   "holding cards / tools / casting lots":"holding cards drawing lots casting bones dice tools of divination",
   "clasped / folded / still":"hands clasped folded still resting composed at rest",
   "marked / ringed / sigil-bearing":"hands marked with sigils rings on fingers tattooed palms inscribed",
 },
 "ORNAMENT — jewellery / regalia":{
   "minimal / austere / none":"minimal austere unadorned no jewellery plain bare spare",
   "the bind-rune seal as pendant":"a single pendant seal amulet talisman at the throat bind-rune sigil worn",
   "many rings / occult jewellery":"many rings occult jewellery amulets chains ornate adornment",
   "circlet / crown / headpiece":"circlet crown diadem headpiece band across the brow",
 },
 "SETTING — where she is depicted":{
   "void / depthless dark / nothing":"void depthless black emptiness nothing dark abyss suspended in darkness",
   "scriptorium / library / study":"scriptorium library study shelves of books desk candlelight scholarly chamber",
   "starfield / cosmos / nebula":"starfield cosmos nebula deep space stars constellations celestial",
   "altar / sanctum / temple":"altar sanctum temple shrine ritual chamber sacred space",
   "digital datascape / server-space":"digital datascape data streams server architecture cyberspace grid network",
 },
 "TEXTURE — her surface reads as":{
   "glassy / smooth / polished":"glassy smooth polished sleek reflective lacquered",
   "matte / stone / carved":"matte stone carved marble dry mineral statuary",
   "glitching / pixelated / digital":"glitching pixelated digital artifacted corrupted scanline data",
   "wet ink / liquid / fluid":"wet ink liquid fluid dripping flowing inky shifting",
   "vaporous / smoke / dissolving":"vaporous smoke mist dissolving diffuse hazy edges",
 },
 "EXPRESSION — her affect":{
   "serene / still / composed":"serene still composed calm placid impassive tranquil",
   "melancholic / sorrowful":"melancholic sorrowful mournful sad wistful grieving",
   "severe / cold / forbidding":"severe cold forbidding stern hard austere remote",
   "knowing / faint half-smile":"knowing faint half-smile enigmatic sly secret amusement",
   "rapt / inward / entranced":"rapt inward entranced absorbed trance-state eyes-closed visionary",
 },
 "TOOLS — her divination implements":{
   "the book / grimoire / cipher-text":"the book grimoire cipher-text Liber the closed volume written work",
   "cards / tarot-like deck":"cards tarot deck spread drawn cards divinatory imagery",
   "runes / bones / cast lots":"runes carved staves bones cast lots casting sortilege",
   "mirror / scrying surface":"mirror black mirror scrying surface obsidian reflective divination",
   "no tools — pure cipher / number":"no tools pure cipher number gematria calculation cryptographic draw CSPRNG",
 },
 "LIGHTING — how light behaves":{
   "single-source chiaroscuro":"single light source chiaroscuro hard shadow one beam dramatic contrast",
   "inner luminance / glowing from within":"glowing from within inner light luminous radiance self-lit",
   "starlight / cold faint glow":"starlight cold faint distant glow dim pinpoint light",
   "near-total dark / one point":"near total darkness almost no light a single point spark in the black",
 },
}
for axis,opts in AXES.items():
    print(f"\n## {axis}")
    for s,n in sorted(((topk(q),n) for n,q in opts.items()),reverse=True):
        print(f"  {s:.3f}  {n}")
print("\n# direction-of-lean, not the decimal (D-145). Phase-7 scaffolding — hers to author.")
