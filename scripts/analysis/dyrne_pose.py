# -*- coding: utf-8 -*-
"""POSE / FRAMING / GAZE for her portrait -- the last concrete-form axis. Method per the lessons:
fiction x2 (who-she-is; FICTION_PERSONALITY_W) shown beside NEUTRAL; read direction not decimal (D-145);
balance-aware (D-199) -- her bearing comes from her PERSONALITY (still, composed, Ni-inward, the
Yr-stave, hands-in-divination), informed by fiction not copied from a character. Rank within each axis."""
import sys, os
os.environ.setdefault("PYTHONUTF8","1")
sys.path.insert(0,"scripts/analysis"); import numpy as np, dyrne_derive as D
V,meta=D.load_index(); m=D.load_model()
dom=np.array([mt["domain"] for mt in meta]); FIC=(dom=="fiction")
def enc(q): qv=m.encode([q])[0]; return qv/(np.linalg.norm(qv)+1e-9)
def topk(q,mode,k=12,ex={"raw","technical"}):
    s=(V@enc(q)).copy()
    if mode=="ficx2": s[FIC]*=2.0
    keep=~np.isin(dom,list(ex)); idx=np.where(keep)[0]
    return float(np.sort(s[idx])[::-1][:k].mean())
AXES={
 "POSE / posture":{
   "seated at her reading, hands over the cards":"seated at a table reading hands over the cards spread leaning into the divination working",
   "standing upright, frontal, iconic / hieratic":"standing upright frontal iconic hieratic still facing forward symmetrical icon composed",
   "seated enthroned, regal, in state":"seated enthroned on a throne regal in state composed sovereign",
   "mid-gesture, casting, hands raised":"mid-gesture casting hands raised conjuring dynamic ritual motion spell",
   "floating / suspended / weightless aeon":"floating suspended weightless levitating ascended aeon drifting in the void",
   "three-quarter turn, contemplative":"three-quarter turn body angled looking aside downcast contemplative quiet",
   "coiled / hunched / withdrawn inward":"coiled hunched curled inward withdrawn folded protective closed",
 },
 "FRAMING / composition":{
   "half-length (waist up)":"half-length waist up torso half body framing",
   "portrait bust (head + shoulders)":"portrait bust head and shoulders close framing face-focused",
   "full figure (whole body + wings)":"full figure full body head to toe whole figure with wings spread",
   "environmental (small figure, vast space)":"environmental wide shot small figure in a vast cathedral void scene setting",
   "extreme close-up (the face)":"extreme close-up face eyes intimate macro detail",
 },
 "GAZE / orientation":{
   "eyes closed, inward / entranced":"eyes closed shut inward meditative serene entranced blind closed eyes",
   "downcast, on the cards":"downcast looking down at the cards table gaze lowered reading",
   "direct frontal gaze at the viewer":"direct gaze meeting the viewer eyes open frontal confronting be-not-afraid",
   "looking away / past the viewer":"looking away into the distance past the viewer averted aside",
 },
}
for axis,opts in AXES.items():
    print(f"\n## {axis}   (NEUTRAL / FICx2)")
    rows=[(topk(q,"ficx2"),topk(q,"neutral"),n) for n,q in opts.items()]
    for fx,nu,n in sorted(rows,reverse=True):
        print(f"   {nu:.3f}  {fx:.3f}   {n}")
print("\n# direction not decimal (D-145); bearing from her personality, fiction-informed not copied (D-199).")
