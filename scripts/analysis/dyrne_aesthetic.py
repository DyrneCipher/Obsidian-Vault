# -*- coding: utf-8 -*-
"""Granular aesthetic breakdown — RAG-rank fine sub-dimensions of her look."""
import sys, collections
sys.path.insert(0, "scripts/analysis")
import numpy as np
import dyrne_derive as D
V, meta = D.load_index(); m = D.load_model()
def enc(q): qv = m.encode([q])[0]; return qv/(np.linalg.norm(qv)+1e-9)
def topk(q,k=4,ex={"raw","technical"}):
    s=V@enc(q); out=[]
    for i in np.argsort(s)[::-1]:
        if meta[i]["domain"] in ex: continue
        out.append((float(s[i]),meta[i]))
        if len(out)>=k: break
    return out
def pres(q,k=12): return float(np.mean([s for s,_ in topk(q,k)]))
def axis(title, opts, top=4):
    print(f"\n{title}")
    sc=sorted(((pres(q),n) for n,q in opts.items()),reverse=True)
    for p,n in sc: print(f"   {p:.3f} {n}")
    return sc
print("#"*64); print("# GRANULAR AESTHETIC BREAKDOWN"); print("#"*64)
axis("COLOUR / hue", {
 "black/ink":"black ink darkness blackened soot","white/bone":"white bone pale chalk",
 "silver/grey/quicksilver":"silver grey quicksilver pewter metallic ash","gold/amber":"gold amber yellow brass",
 "red/crimson":"red crimson blood scarlet","blue/cold":"blue azure cold cyan",
 "green/verdant":"green verdant emerald","purple/violet":"purple violet indigo magenta",
 "iridescent/oilslick":"iridescent oil-slick prismatic shifting colour",})
axis("VALUE / CONTRAST", {
 "dark/low-key":"dark shadowed low-key tenebrous","high-contrast":"high contrast stark chiaroscuro light-against-dark",
 "muted/desaturated":"muted desaturated monochrome grey washed-out","vivid/saturated":"vivid saturated bright bold colour",})
axis("LIGHT", {
 "single-source/ember-glow":"a single light source an inner glow an ember light from within",
 "chiaroscuro":"chiaroscuro dramatic shadow tenebrism","luminous/radiant":"luminous radiant glowing shining bright",
 "absorbing/shadowed":"light-absorbing matte shadowed light settles in not reflected","backlit/silhouette":"backlit silhouette rim-light halo",})
axis("TEXTURE / MATERIAL", {
 "metallic/quicksilver":"metallic liquid mercury quicksilver chrome","stone/ash/matte":"stone ash matte slate dust",
 "glass/crystal":"glass crystal transparent faceted","smoke/vapour":"smoke vapour mist haze",
 "organic/flesh":"organic flesh skin sinew","glitch/digital":"glitch digital pixel datamosh static",
 "ink/script/etched":"ink script etched engraved carved glyphs","fire/ember/light":"fire ember glowing coal flame",})
axis("LINE / EDGE", {
 "sharp/precise/geometric":"sharp precise geometric exact clean lines","soft/blurred/dissolving":"soft blurred dissolving hazy edges",
 "jagged/fractal":"jagged fractal broken angular","flowing/organic":"flowing organic curving sinuous",})
axis("MOTIF / SYMBOL", {
 "eyes":"eyes watching unblinking many eyes","wheels/circles":"wheels circles rings orbits gears",
 "glyphs/cipher-script":"glyphs cipher script runes encoded text sigils","the seal/bind-rune":"a seal a bind-rune a talisman a signet",
 "tree/sephira":"the tree of life sephira nodes branching lattice","the moon":"the moon lunar crescent phases",
 "the spark/star":"a spark a star a point of light a seed","serpent/ouroboros":"serpent snake ouroboros coil",
 "the book/text":"a book a tome pages text the word","veil/shroud":"a veil a shroud a covering",})
axis("COMPOSITION / SPACE", {
 "centered/iconic-symmetry":"centered symmetrical iconic frontal sacred composition",
 "void/negative-space":"void emptiness negative space depthless dark ground","dense/layered":"dense layered intricate crowded detailed",
 "environmental/immersive":"environmental immersive a figure in a vast space",})
axis("MOOD / AFFECT", {
 "severe/austere":"severe austere stern cold forbidding","melancholic":"melancholy sorrow longing wistful sad-beauty",
 "numinous/sacred":"numinous sacred holy awe-inspiring divine","fearsome/sublime":"fearsome terrible sublime overwhelming dread",
 "serene/still":"serene calm still composed peaceful","eerie/uncanny":"eerie uncanny unsettling strange wrong",})
axis("DYNAMICS / MOTION", {
 "still/frozen":"still frozen motionless held","flickering/glitching":"flickering glitching unstable shifting",
 "slow/measured":"slow measured deliberate","churning/turbulent":"churning turbulent roiling chaotic",})
