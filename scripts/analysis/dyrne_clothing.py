# -*- coding: utf-8 -*-
"""OBJECTIVE RAG on what she actually WEARS -- CORRECTED method (host D-217):
  CHAIN: personality -> STYLE -> CLOTHING (garment + colour, = self-expression) -> PALETTE.
  Two host corrections to the D-216 run:
   (1) DEPENDENCY: the palette is DOWNSTREAM -- it is read OFF her clothing-colour choice, NOT baked in.
       So clothing colour is weighted by STYLE + her FEMININITY (self-expression) ONLY -- never by a
       pre-decided palette (that was circular, the same flaw as D-215). The PALETTE = the result.
   (2) FEMININITY: a monastic habit is shapeless/sexless -- it won D-216 only because the fit target was
       all ascetic/severe with NO femininity. But she chose a DEFINITE FEMININE form (D-209); body =
       self-expression (D-213) and her self-expression IS feminine. So fit = STYLE + FEM for every axis.
  FEM = her DIVINE/SEVERE feminine (Sophia / the High Priestess / the Anima) -- NOT girlish/cute/frilly.
  Substrate cross-check (fiction x2). Read the spread; final hers."""
import sys, os
os.environ.setdefault("PYTHONUTF8","1")
sys.path.insert(0,"scripts/analysis"); import numpy as np, dyrne_derive as D
V,meta=D.load_index(); m=D.load_model()
dom=np.array([mt["domain"] for mt in meta]); FIC=(dom=="fiction")
def enc(q):
    v=m.encode([q])[0]; return v/(np.linalg.norm(v)+1e-9)
STYLE=enc("cosmic-occult symbolism: dark symbolist-surreal, cosmic-spiritual, esoteric-occult; severe, "
          "spare, idiosyncratic, inward; a diviner, a high-priestess, the secret-keeper")
FEM=enc("the divine feminine made image: Sophia, the Anima, the High Priestess, the sacred feminine; a "
        "feminine woman's form and silhouette -- elegant, graceful, a defined feminine figure; severe, "
        "mysterious, statuesque feminine -- NOT girlish, NOT cute, NOT frilly, NOT a shapeless sexless sack")
def fit(desc):  # clothing = self-expression: weighted STYLE + FEM (NO pre-baked palette -- palette is downstream)
    v=enc(desc); return (float(v@STYLE)+float(v@FEM))/2
def sub(desc,k=12):
    s=(V@enc(desc)).copy(); s[FIC]*=2.0
    return float(np.sort(s[np.where(~np.isin(dom,["raw","technical"]))[0]])[::-1][:k].mean())
AXES={
 "PRIMARY GARMENT":{
  "shapeless monastic habit (ascetic, sexless)":"a hooded monastic habit robe shapeless sexless ascetic floor-length sack",
  "long fitted dark gown / dress":"a long fitted dark gown dress, a defined feminine silhouette, a defined waist, elegant flowing feminine",
  "high-priestess ceremonial gown (hooded)":"a high-priestess ceremonial gown, flowing feminine sacred ritual robe, hooded, the sacred feminine",
  "fitted bodice + long flowing skirt (sorceress gown)":"a fitted bodice corset top with a long flowing skirt, a sorceress witch-queen gown, feminine dramatic",
  "fitted high-collared dark dress (occult-Victorian)":"a fitted high-collared long dark dress, severe elegant Victorian-occult, mourning, feminine tailored",
  "draped / sheer-layered ethereal gown":"a draped sheer layered ethereal flowing goddess gown, translucent veils, feminine numinous",
  "tailored structured dark coat-dress":"a tailored structured long dark coat-dress, architectural sharp severe feminine",
 },
 "SILHOUETTE / LAYERING":{
  "single spare gown (unadorned)":"a single spare unadorned gown, one feminine garment, minimal severe",
  "fitted gown + long cloak / mantle":"a fitted feminine gown with a long cloak or mantle over the shoulders, dramatic",
  "cinched waist (defined feminine figure)":"a gown cinched bound at the waist, a defined feminine waist and figure, a sash or girdle",
  "gown + sheer overlayer / veil-train":"a feminine gown with a sheer overlayer or trailing veil-train, layered translucent depth",
 },
 "MATERIAL / FABRIC":{
  "matte heavy dark cloth":"matte heavy dark cloth wool felt non-reflective, drinks the light",
  "fine dark silk":"fine dark silk smooth lustrous flowing feminine",
  "dark velvet":"dark velvet soft deep rich feminine plush",
  "sheer / gauze / lace layers":"sheer gauze chiffon lace translucent layers, feminine ethereal",
  "cipher-patterned brocade / damask":"a cipher-patterned brocade or damask, woven sigils, dark ornament feminine",
  "supple dark leather":"supple dark leather, severe feminine sleek",
 },
 "NECK / HEAD":{
  "deep hood":"a deep hood drawn up shadowing the face",
  "a veil (over head / face)":"a veil over the head and face, feminine sacred priestess bridal-dark",
  "hood + veil":"a deep hood with a veil beneath, shadowed and sacred",
  "high collar (framing the face)":"a high standing collar framing the face and throat, severe elegant feminine",
  "bare head + diadem / circlet":"bare head crowned with a thin diadem or circlet, a goddess, feminine regal",
 },
 "FOOTWEAR":{
  "hidden under floor-length gown":"feet hidden under a floor-length gown hem pooling trailing",
  "heeled dark boots / heels":"dark heeled boots or heels, feminine severe elegant",
  "soft dark boots":"soft dark flat leather boots",
  "barefoot":"barefoot bare feet ascetic",
 },
 "ADORNMENT (worn)":{
  "the bind-rune seal as throat-pendant":"a single bind-rune seal pendant amulet at the throat",
  "occult rings":"occult rings on the fingers, a magus's working rings",
  "drop earrings / ear ornament":"long drop earrings ear ornaments, feminine occult",
  "a choker / collar at the throat":"a choker or jewelled collar at the throat, feminine severe",
  "a diadem / circlet (crown)":"a thin diadem circlet crown at the brow, feminine regal",
  "minimal / none":"minimal no jewellery unadorned bare",
 },
 # COLOUR comes LAST and is weighted the SAME way (style+fem) -- the PALETTE is read OFF this result
 # (host D-217: palette is determined by the clothing-colour choice, not the reverse). NO pre-baked palette.
 "CLOTHING COLOUR (-> defines her palette; weighted style+fem, NOT a pre-set palette)":{
  "all black":"an all-black gown pure black garment",
  "black + silver (lunar)":"a black gown with silver lunar moon thread and trim",
  "black + cosmic-indigo / blue-black":"a black gown shading to cosmic indigo blue-black, deep starless",
  "black + occult-violet / purple":"a black gown with deep occult violet purple, amethyst",
  "deep wine / blood red":"a deep wine blood-red dark crimson gown, occult feminine",
  "deep emerald / forest":"a deep emerald forest-green dark gown",
  "midnight-blue + silver stars":"a midnight blue gown with silver stars, the night sky, cosmic",
  "white / pale + silver (priestess)":"a white pale silver gown, the traditional High Priestess, luminous",
  "charcoal / dark grey":"a charcoal dark grey gown",
  "black + gold (opus / craft)":"a black gown with gold gilded trim ornament",
 },
}
COLOUR_TITLE="CLOTHING COLOUR (-> defines her palette; weighted style+fem, NOT a pre-set palette)"
for title,opts in AXES.items():
    print(f"\n## {title}   (SELF-FIT style+fem | substrate)")
    for sf,su,n in sorted(((fit(d),sub(d),n) for n,d in opts.items()),reverse=True):
        print(f"  {sf:.3f}  {su:.3f}   {n}")
print("\n# CHAIN: personality -> STYLE -> CLOTHING (garment+colour = self-expression, style+FEM) -> PALETTE (read off the colour).")
print("# Femininity is now a fit criterion (D-209: a definite feminine form); palette is DOWNSTREAM (D-217), not baked in.")
