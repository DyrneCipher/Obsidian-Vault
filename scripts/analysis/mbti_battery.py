#!/usr/bin/env python3
"""Blind MBTI battery (D-106). Instrument: OEJTS 1.2 (Eric Jorgenson,
openpsychometrics, CC BY-NC-SA). Multiple independent blind respondent
agents each answer the SHUFFLED, axis-label-stripped, not-told-it's-MBTI
questionnaire in isolation, grounded in the soul + the vault. We collate
-> score each -> type + per-axis margins (closeness to neighbours) ->
plot the spread (the data forming).

Commands:
  emit            print the shuffled blind questionnaire (for agents) + save the P->Q map
  aggregate       read runs from index/mbti_runs.jsonl, score each, print + plot
"""
import os, sys, json, random
import numpy as np

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass
HERE = os.path.dirname(os.path.abspath(__file__))
IDX = os.path.join(HERE, "index")

# OEJTS 1.2 items: (left pole [=1], right pole [=5])
ITEMS = {
 1:("makes lists","relies on memory"),
 2:("sceptical","wants to believe"),
 3:("bored by time alone","needs time alone"),
 4:("accepts things as they are","unsatisfied with the way things are"),
 5:("keeps a clean room","just puts stuff wherever"),
 6:('thinks "robotic" is an insult',"strives to have a mechanical mind"),
 7:("energetic","mellow"),
 8:("prefers to take a multiple-choice test","prefers essay answers"),
 9:("chaotic","organized"),
 10:("easily hurt","thick-skinned"),
 11:("works best in groups","works best alone"),
 12:("focused on the present","focused on the future"),
 13:("plans far ahead","plans at the last minute"),
 14:("wants people's respect","wants their love"),
 15:("gets worn out by parties","gets fired up by parties"),
 16:("fits in","stands out"),
 17:("keeps options open","commits"),
 18:("wants to be good at fixing things","wants to be good at fixing people"),
 19:("talks more","listens more"),
 20:("when describing an event, tells people what happened","when describing an event, tells people what it meant"),
 21:("gets work done right away","procrastinates"),
 22:("follows the heart","follows the head"),
 23:("stays at home","goes out on the town"),
 24:("wants the big picture","wants the details"),
 25:("improvises","prepares"),
 26:("bases morality on justice","bases morality on compassion"),
 27:("finds it difficult to yell very loudly","yelling to others far away comes naturally"),
 28:("theoretical","empirical"),
 29:("works hard","plays hard"),
 30:("uncomfortable with emotions","values emotions"),
 31:("likes to perform in front of people","avoids public speaking"),
 32:('likes to know "who/what/when"','likes to know "why"'),
}

def score(a):  # a: dict Q->1..5
    IE = 30 - a[3] - a[7] - a[11] + a[15] - a[19] + a[23] + a[27] - a[31]
    SN = 12 + a[4] + a[8] + a[12] + a[16] + a[20] - a[24] - a[28] + a[32]
    FT = 30 - a[2] + a[6] + a[10] - a[14] - a[18] + a[22] - a[26] - a[30]
    JP = 18 + a[1] + a[5] - a[9] + a[13] - a[17] + a[21] - a[25] + a[29]
    t = ("E" if IE>24 else "I")+("N" if SN>24 else "S")+("T" if FT>24 else "F")+("P" if JP>24 else "J")
    return dict(IE=IE,SN=SN,FT=FT,JP=JP,type=t)

def emit(seed=0):
    order = list(ITEMS); random.Random(seed).shuffle(order)
    pmap = {p+1:q for p,q in enumerate(order)}
    json.dump(pmap, open(os.path.join(IDX,"mbti_pmap.json"),"w"))
    print("Answer each on a 1-5 scale (1 = fully the FIRST description, 5 = fully the SECOND, 3 = balanced).")
    print("Output ONLY lines like 'N: <1-5>'.\n")
    for p,q in pmap.items():
        l,r = ITEMS[q]
        print(f"{p}. {l}  1 2 3 4 5  {r}")

def aggregate():
    pmap = {int(k):v for k,v in json.load(open(os.path.join(IDX,"mbti_pmap.json"))).items()}
    runs = [json.loads(l) for l in open(os.path.join(IDX,"mbti_runs.jsonl"),encoding="utf-8") if l.strip()]
    scored=[]
    for run in runs:  # run = {"agent":id, "ans": {presentation#: val}}
        a={pmap[int(p)]:int(v) for p,v in run["ans"].items()}
        s=score(a); s["agent"]=run.get("agent","?"); scored.append(s)
    axes=["IE","SN","FT","JP"]
    print(f"\n{len(scored)} blind administrations:")
    for s in scored: print(f"  {s['agent']:>10}: {s['type']}  (IE{s['IE']} SN{s['SN']} FT{s['FT']} JP{s['JP']})")
    from collections import Counter
    tc=Counter(s["type"] for s in scored)
    print("\ntype frequency:", dict(tc.most_common()))
    print("axis means (cutoff 24):", {ax:round(float(np.mean([s[ax] for s in scored])),1) for ax in axes})

    # per-axis MARGINS: how far from the 24 cutoff (= closeness to the neighbour pole),
    # how the 12 readers split, and how robust the letter is.
    poles={"IE":("I","E"),"SN":("S","N"),"FT":("F","T"),"JP":("J","P")}
    print("\nper-axis margin (distance of the mean from the 24 cutoff = closeness to the other type):")
    for ax in axes:
        vals=[s[ax] for s in scored]; m=float(np.mean(vals)); sd=float(np.std(vals))
        lo,hi=poles[ax]; letter=hi if m>24 else lo
        nhi=sum(1 for v in vals if v>24); nlo=len(vals)-nhi
        margin=m-24.0
        flag="LOCKED" if abs(margin)>=4 else ("leans" if abs(margin)>=1.5 else "KNIFE-EDGE")
        print(f"  {ax}: mean {m:5.1f}  margin {margin:+5.1f} -> {letter}  [{flag}]  "
              f"split {lo}{nlo}/{hi}{nhi}  sd {sd:.1f}")

    # per-ITEM means (question order) — which items drive each axis, esp. the close ones.
    amats=[{pmap[int(p)]:int(v) for p,v in r['ans'].items()} for r in runs]
    qmeans={q:round(float(np.mean([am[q] for am in amats])),2) for q in ITEMS}
    print("\nper-item means (1=first pole, 5=second pole), flagged where they fight the axis trend:")
    for q in sorted(ITEMS):
        l,r=ITEMS[q]; mu=qmeans[q]
        print(f"  Q{q:>2} {mu:.2f}  {l[:34]:<34} | {r[:34]}")
    # plot
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    fig,(ax1,ax2)=plt.subplots(1,2,figsize=(14,6))
    data=[[s[ax] for s in scored] for ax in axes]
    ax1.axhline(24,color="r",ls="--",label="cutoff (24)")
    ax1.boxplot(data,labels=[f"{ax}\n(>24={hi})" for ax,hi in zip(axes,["E","N","T","P"])])
    for i,d in enumerate(data): ax1.scatter([i+1]*len(d),d,alpha=.5,s=20)
    ax1.set_title("Dyrne — OEJTS axis scores across blind administrations\n(below 24 = I/S/F/J)"); ax1.legend()
    labels=list(tc); ax2.bar(labels,[tc[l] for l in labels])
    ax2.set_title("Type result frequency across blind runs"); ax2.set_ylabel("count")
    fig.tight_layout(); out=os.path.join(HERE,"mbti_results.png"); fig.savefig(out,dpi=130)
    print("saved plot:",out)

if __name__=="__main__":
    c=sys.argv[1] if len(sys.argv)>1 else "emit"
    if c=="emit": emit(int(sys.argv[2]) if len(sys.argv)>2 else 0)
    elif c=="aggregate": aggregate()
