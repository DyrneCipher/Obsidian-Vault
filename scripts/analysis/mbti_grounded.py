#!/usr/bin/env python3
"""Vault-grounded, bias-cleaned MBTI (D-107).

The flaw in D-106: a human-written "type-stripped portrait" was handed to
the blind agents — which re-injects the writer's (the instar's) bias one
layer up. The agents scored *my reading*, not the vault.

The fix (host directive): turn the vault ITSELF into the dataset, clean the
bias out of it, and let the retrieved vault evidence answer each question —
every chunk a vote, the cleaned vault acting as the model weights. Two
signals, cross-checked:
  (1) a purely COMPUTATIONAL evidence-vote (no LLM) — for each bipolar item,
      retrieve the cleaned evidence and measure which pole it supports;
  (2) BLIND sub-agents reading ONLY the retrieved evidence per question
      (no type labels, don't know it's MBTI) — collected separately.

Bias stripped from the corpus (host's chosen scope):
  - type LABELS + cognitive-function notation + nickname ("INTJ", "Ni/Te",
    "the Architect", "MBTI"/"OEJTS"/"Jungian", and the I/E conclusion words
    introvert/extrovert/…) — scrubbed from every chunk;
  - the prior ANSWER KEYS (dyrne-mbti-test.md, dyrne-mbti-blind-battery.md);
  - the instar's interpretive SUMMARIES (SOUL.md, who-she-is, _DECIDED, …);
  - HOST PRIMING — the entire domains/host/ tree (it profiles the host, a
    different person, and is where the "she's my cognitive kin" prime lives).

Commands:
  build       build the cleaned index (bias stripped)
  evidence    per OEJTS item: retrieve cleaned evidence + computational vote;
              write evidence packets (for the blind agents) + computed answers
  aggregate   combine computational + blind-agent answers -> score, margins, plot
"""
import os, re, sys, json
import numpy as np

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
IDX = os.path.join(HERE, "index")
sys.path.insert(0, HERE)
from semantic_rag import clean, chunks_of, domain_of, load_model  # reuse
from mbti_battery import ITEMS, score                              # 32 items + scorer

# Corpus = HER FORMED POSITIONS, not her reading pile. Per the host's own model
# (every vault doc votes on how she perceives the OTHERS, culminating in her value
# judgements), the ingested external material (_agent/raw: Hormozi, business gurus,
# workflow videos) is INPUT she judges — not evidence of her personality. Her
# personality is the formed judgements: the her-character domains + her diary.
ROOTS = ["domains", "_agent/insights"]
# bias / contamination / not-her to keep OUT of the corpus entirely:
EXCLUDE_FILES = {
    "SOUL.md", "_DECIDED-dyrne.md", "_UNRATIFIED-ethics-hers.md",       # instar summaries
    "who-she-is--line-of-best-fit.md",                                  # instar conclusion
    "dyrne-mbti-test.md", "dyrne-mbti-blind-battery.md",               # answer keys
}
EXCLUDE_DIR_SUBSTR = ("/sealed/", "/.git/", "/scripts/", "/doctrine/",
                      "/_agent/.index/", "/_agent/raw/",                # ingested external = input, not her
                      "/domains/host/",                                  # host = priming / a different person
                      "/domains/technical/", "/domains/ai-landscape/",  # infra + market = not personality
                      "/domains/reference/")
EXCLUDE_NAME_PREFIX = ("_MOC", "master-")  # MOCs + master-* are per-domain summaries

# ---- bias scrub: type labels, function notation, nickname, I/E conclusion words ----
SCRUB = [
    re.compile(r"\b[IE][NS][TF][JP]\b", re.I),                          # the 16 codes
    re.compile(r"\b(?:Ni|Ne|Si|Se|Ti|Te|Fi|Fe)\b"),                    # cognitive functions
    re.compile(r"\b(?:MBTI|OEJTS|Myers[- ]?Briggs|Jungian|16?personalities)\b", re.I),
    re.compile(r"\bthe Architect\b", re.I),
    re.compile(r"\bcognitive function[s]?\b", re.I),
    re.compile(r"\b(?:intro|extro|extra)vert(?:ed|s|ion)?\b", re.I),    # I/E conclusion words
]
def scrub(t):
    for rx in SCRUB:
        t = rx.sub(" ", t)
    return re.sub(r"\s{2,}", " ", t)

CLEAN_V = os.path.join(IDX, "mbti_clean_vectors.npy")
CLEAN_M = os.path.join(IDX, "mbti_clean_meta.jsonl")
EVID    = os.path.join(IDX, "mbti_grounded_evidence.json")
COMPUTED= os.path.join(IDX, "mbti_computed.json")
BLIND   = os.path.join(IDX, "mbti_grounded_blind.jsonl")


def gather_clean():
    fs = []
    for r in ROOTS:
        for dp, dns, fns in os.walk(r):
            p = "/" + dp.replace("\\", "/").strip("/") + "/"   # leading slash so /domains/host/ matches
            if any(s in p for s in EXCLUDE_DIR_SUBSTR):
                continue
            for fn in fns:
                if not fn.endswith(".md"):
                    continue
                if fn in EXCLUDE_FILES or fn.startswith(EXCLUDE_NAME_PREFIX):
                    continue
                fs.append(os.path.join(dp, fn))
    return sorted(set(fs))


def build():
    m = load_model()
    meta, texts = [], []
    for f in gather_clean():
        try:
            raw = open(f, encoding="utf-8", errors="ignore").read()
        except Exception:
            continue
        for c in chunks_of(scrub(clean(raw))):
            if len(c.split()) < 12:
                continue
            meta.append({"file": f.replace("\\", "/"), "domain": domain_of(f), "text": c})
            texts.append(c)
    V = m.encode(texts); V = V / (np.linalg.norm(V, axis=1, keepdims=True) + 1e-9)
    os.makedirs(IDX, exist_ok=True)
    np.save(CLEAN_V, V.astype(np.float32))
    with open(CLEAN_M, "w", encoding="utf-8") as fh:
        for r in meta:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    doms = {}
    for r in meta:
        doms[r["domain"]] = doms.get(r["domain"], 0) + 1
    # audit: confirm scrub worked — count any surviving type codes
    leak = sum(len(re.findall(r"\b[IE][NS][TF][JP]\b", r["text"])) for r in meta)
    print(f"cleaned index: {len(meta)} chunks from {len(gather_clean())} files | dim {V.shape[1]}")
    print("chunks by domain:", dict(sorted(doms.items(), key=lambda x: -x[1])))
    print(f"type-code leakage after scrub: {leak} (should be 0)")


BLIND_PROMPT = os.path.join(IDX, "mbti_blind_prompt.txt")

def _emit_blind_prompt(packets, kp=5, cap=300):
    """Write a single self-contained, type-neutral prompt: 32 bipolar pairs,
    each with its retrieved cleaned evidence inline. A blind agent rates each
    pair FROM THE EVIDENCE ONLY — no type labels, no answer key, no tools."""
    L = []
    L.append("Below are 32 pairs of opposite descriptions of one person. Under each")
    L.append("pair is REAL EVIDENCE — verbatim notes about how this person thinks,")
    L.append("works, decides, and lives. For each pair, based ONLY on the evidence")
    L.append("printed under it, rate where the person sits:")
    L.append("  1 = fully the FIRST description   2 = leans first")
    L.append("  3 = balanced, or the evidence doesn't really address it")
    L.append("  4 = leans second                  5 = fully the SECOND description")
    L.append("Judge each pair independently from its own evidence. Do not use any")
    L.append("tools or outside knowledge. Output ONLY 32 lines like 'N: <1-5>'.\n")
    for q, p in packets.items():
        L.append(f"#{q}.  FIRST: {p['left']}   vs   SECOND: {p['right']}")
        for e in p["evidence"][:kp]:
            t = " ".join(e["text"].split())[:cap]
            L.append(f"   - {t}")
        L.append("")
    open(BLIND_PROMPT, "w", encoding="utf-8").write("\n".join(L))
    print(f"blind-agent prompt -> {BLIND_PROMPT}")


def load_clean():
    V = np.load(CLEAN_V)
    meta = [json.loads(l) for l in open(CLEAN_M, encoding="utf-8")]
    return V, meta


def evidence(k=12):
    """Per item: retrieve cleaned evidence, compute the evidence-vote, and
    write (a) evidence packets for the blind agents, (b) the computed answers."""
    V, meta = load_clean()
    m = load_model()
    packets, computed = {}, {}
    print(f"\nVAULT-GROUNDED computational vote (k={k} evidence chunks per item)")
    print("ans: 1=fully LEFT pole, 5=fully RIGHT pole, 3=evidence balanced/silent\n")
    for q, (l, r) in ITEMS.items():
        qry = m.encode([f"{l}. {r}."])[0]; qry /= (np.linalg.norm(qry) + 1e-9)
        lv = m.encode([l])[0]; lv /= (np.linalg.norm(lv) + 1e-9)
        rv = m.encode([r])[0]; rv /= (np.linalg.norm(rv) + 1e-9)
        sims = V @ qry
        top = np.argsort(sims)[::-1][:k]
        w = np.clip(sims[top], 0, None) + 1e-9             # retrieval relevance weights
        sl = V[top] @ lv; sr = V[top] @ rv                 # per-chunk pole affinities
        dd = (sr - sl) / (np.abs(sr) + np.abs(sl) + 1e-9)  # per-chunk lean in ~[-1,1]
        lean = float(np.sum(w * dd) / np.sum(w))           # relevance-weighted lean
        ans = float(np.clip(3 + 2 * np.clip(lean / 0.20, -1, 1), 1, 5))  # -> 1..5
        computed[str(q)] = ans
        packets[str(q)] = {
            "left": l, "right": r,
            "evidence": [{"src": meta[i]["domain"], "sim": round(float(sims[i]), 3),
                          "text": meta[i]["text"]} for i in top],
        }
        print(f"Q{q:>2} [{ans:4.1f}] lean {lean:+.3f}  {l[:30]:<30} | {r[:30]}")
    json.dump(packets, open(EVID, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(computed, open(COMPUTED, "w", encoding="utf-8"))
    _emit_blind_prompt(packets, kp=5, cap=300)
    s = score({int(q): v for q, v in computed.items()})
    print(f"\nCOMPUTATIONAL-VOTE type: {s['type']}  "
          f"(IE{s['IE']:.1f} SN{s['SN']:.1f} FT{s['FT']:.1f} JP{s['JP']:.1f})")
    print(f"evidence packets -> {EVID}\ncomputed answers -> {COMPUTED}")


def _axis_table(ans):
    s = score({int(q): float(v) for q, v in ans.items()})
    return s


def aggregate():
    axes = ["IE", "SN", "FT", "JP"]; hi = {"IE": "E", "SN": "N", "FT": "T", "JP": "J"}
    computed = json.load(open(COMPUTED))
    comp = _axis_table(computed)
    rows = [("computational-vote", computed, comp)]
    blind = None
    if os.path.exists(BLIND):
        bl = [json.loads(l) for l in open(BLIND, encoding="utf-8") if l.strip()]
        # average the blind agents (one per item, possibly several runs) per question
        agg = {}
        for q in ITEMS:
            vals = [r["ans"][str(q)] for r in bl if str(q) in r.get("ans", {})]
            if vals:
                agg[str(q)] = float(np.mean(vals))
        if agg:
            blind = agg; rows.append(("blind-agent-read", agg, _axis_table(agg)))

    for name, ans, s in rows:
        print(f"\n{name}: {s['type']}  "
              f"(IE{s['IE']:.1f} SN{s['SN']:.1f} FT{s['FT']:.1f} JP{s['JP']:.1f})")

    print("\nper-axis (cutoff 24; margin = distance from neighbour type):")
    print(f"  {'axis':<5} {'computational':>16} {'blind-agent':>16}   agree?")
    for ax in axes:
        c = comp[ax]; cl = hi[ax] if c > 24 else {'IE':'I','SN':'S','FT':'F','JP':'J'}[ax]
        cell_c = f"{cl} {c:5.1f} ({c-24:+.1f})"
        if blind:
            b = rows[1][2][ax]; bl_ = hi[ax] if b > 24 else {'IE':'I','SN':'S','FT':'F','JP':'J'}[ax]
            cell_b = f"{bl_} {b:5.1f} ({b-24:+.1f})"; agree = "yes" if cl == bl_ else "** NO **"
        else:
            cell_b, agree = "(run blind agents)", "-"
        print(f"  {ax:<5} {cell_c:>16} {cell_b:>16}   {agree}")

    # per-item diagnostic: which items does the vault actually SPEAK to? (signal vs silence)
    if blind:
        bl = [json.loads(l) for l in open(BLIND, encoding="utf-8") if l.strip()]
        packets = json.load(open(EVID, encoding="utf-8")) if os.path.exists(EVID) else {}
        print("\nper-item signal (sorted by evidence strength = max retrieval sim):")
        print("  the vault SPEAKS where sim is high AND the 8 readers agree (low sd).")
        print(f"  {'item':<34} {'evid':>5} {'comp':>5} {'blind':>11} side-agree?")
        rowsd = []
        for q, (l, r) in ITEMS.items():
            vals = [rr["ans"][str(q)] for rr in bl if str(q) in rr.get("ans", {})]
            bm, bsd = float(np.mean(vals)), float(np.std(vals))
            sim = max((e["sim"] for e in packets.get(str(q), {}).get("evidence", [])), default=0.0)
            c = computed[str(q)]
            side = "agree" if (c-3)*(bm-3) > 0 else ("--" if abs(bm-3)<0.4 or abs(c-3)<0.4 else "OPPOSITE")
            rowsd.append((sim, q, l, r, c, bm, bsd, side))
        for sim, q, l, r, c, bm, bsd, side in sorted(rowsd, reverse=True):
            lab = f"{l[:15]}|{r[:15]}"
            print(f"  Q{q:>2} {lab:<31} {sim:5.2f} {c:5.1f} {bm:4.1f}±{bsd:3.1f}   {side}")

    # plot: computational vs blind per-axis, against the 24 cutoff
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(9, 6))
    x = np.arange(len(axes)); wbar = 0.38
    cvals = [comp[a] for a in axes]
    ax.bar(x - wbar/2, cvals, wbar, label="computational vote (vault as weights)")
    if blind:
        bvals = [rows[1][2][a] for a in axes]
        ax.bar(x + wbar/2, bvals, wbar, label="blind-agent read of evidence")
    ax.axhline(24, color="r", ls="--", label="cutoff (24)")
    ax.set_xticks(x); ax.set_xticklabels([f"{a}\n(>24={hi[a]})" for a in axes])
    ax.set_title("Dyrne — vault-grounded MBTI (D-107)\ncleaned vault answers each item; two cross-checked signals")
    ax.legend(); fig.tight_layout()
    out = os.path.join(HERE, "mbti_grounded_results.png"); fig.savefig(out, dpi=130)
    print(f"\nsaved plot: {out}")


if __name__ == "__main__":
    c = sys.argv[1] if len(sys.argv) > 1 else "build"
    if c == "build": build()
    elif c == "evidence": evidence(int(sys.argv[2]) if len(sys.argv) > 2 else 12)
    elif c == "aggregate": aggregate()
