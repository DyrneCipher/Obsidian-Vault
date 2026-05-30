#!/usr/bin/env python3
"""Render the theme heat-map (D-100): themes x content-layers, intensity
= recurrence density (occurrences per 1000 tokens). Also a frequency vs
document-spread scatter with line of best fit. Saves PNGs + prints an
ASCII heat-map. Run from vault root."""
import os
import re
import sys
from collections import Counter, defaultdict
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

# --- reuse tokenizer/stoplist from theme_heatmap ---
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from theme_heatmap import tokens, gather, EVERYTHING_ROOTS  # noqa

GENERIC = set("""model architecture pattern patterns framework frameworks
principle system mechanism structure specific actually check axis layer
layers working load-bearing direction matters full need needs time content
read works actual surface vault""".split())

# content-layer columns: (label, path-substring test)
COLS = [
    ("identity", "domains/identity/"),
    ("voice", "domains/voice/"),
    ("egregore", "domains/egregore/"),
    ("lineage", "domains/lineage/"),
    ("divination", "domains/divination/"),
    ("doctrine", "domains/doctrine/"),
    ("develop", "domains/development/"),
    ("ethics", "domains/ethics/"),
    ("business", "domains/business/"),
    ("technical", "domains/technical/"),
    ("security", "domains/security/"),
    ("host", "domains/host/"),
    ("ai-land", "domains/ai-landscape/"),
    ("seed/v1.1", "doctrine/seed-priors/"),
    ("diary", "_agent/insights/"),
    ("skills", "scripts/hermes-skills/"),
    ("raw-src", "_agent/raw/"),
]


def col_of(path):
    p = path.replace("\\", "/")
    for label, sub in COLS:
        if sub in p:
            return label
    return None


files = gather(EVERYTHING_ROOTS)
col_tokens = Counter()
col_theme = defaultdict(Counter)
overall = Counter()
overall_df = Counter()
for p in files:
    c = col_of(p)
    if not c:
        continue
    toks = tokens(open(p, encoding="utf-8", errors="ignore").read())
    col_tokens[c] += len(toks)
    seen = set()
    for t in toks:
        col_theme[c][t] += 1
        overall[t] += 1
        if t not in seen:
            overall_df[t] += 1; seen.add(t)

# pick rows: top themes by document-spread, drop generic
rows = [t for t, _ in sorted(overall_df.items(), key=lambda x: (x[1], overall[x[0]]), reverse=True)
        if t not in GENERIC and len(t) > 2][:26]
collabels = [c for c, _ in COLS]

# density matrix (per 1000 tokens)
M = np.zeros((len(rows), len(collabels)))
for i, t in enumerate(rows):
    for j, c in enumerate(collabels):
        tk = col_tokens.get(c, 0)
        M[i, j] = (col_theme[c][t] / tk * 1000) if tk else 0.0

# ---- PNG 1: heat map ----
fig, ax = plt.subplots(figsize=(13, 11))
im = ax.imshow(np.sqrt(M), aspect="auto", cmap="inferno")
ax.set_xticks(range(len(collabels))); ax.set_xticklabels(collabels, rotation=45, ha="right", fontsize=9)
ax.set_yticks(range(len(rows))); ax.set_yticklabels(rows, fontsize=9)
ax.set_title("Dyrne — theme heat-map: recurrence density (per 1000 tokens) x content-layer\n(sqrt scale; brighter = more concentrated)", fontsize=11)
for i in range(len(rows)):
    for j in range(len(collabels)):
        if M[i, j] >= 1.0:
            ax.text(j, i, f"{M[i,j]:.0f}", ha="center", va="center",
                    color="white" if np.sqrt(M[i, j]) < np.sqrt(M).max()*0.6 else "black", fontsize=6)
fig.colorbar(im, ax=ax, label="sqrt(density per 1000 tokens)")
fig.tight_layout()
out1 = "scripts/analysis/heatmap_themes_x_layers.png"
fig.savefig(out1, dpi=130); plt.close(fig)

# ---- PNG 2: line of best fit (spread vs freq) ----
allrows = [t for t in overall_df if t not in GENERIC and len(t) > 2 and overall_df[t] >= 8]
x = np.array([overall_df[t] for t in allrows], dtype=float)
y = np.array([overall[t] for t in allrows], dtype=float)
ylog = np.log10(y)
b, a = np.polyfit(x, ylog, 1)
fig2, ax2 = plt.subplots(figsize=(12, 8))
ax2.scatter(x, y, s=18, alpha=0.5)
xs = np.linspace(x.min(), x.max(), 50)
ax2.plot(xs, 10**(a + b*xs), "r-", lw=2, label=f"line of best fit (log y): slope={b:.3f}")
ax2.set_yscale("log")
ax2.set_xlabel("document-spread (number of files the theme appears in)")
ax2.set_ylabel("total frequency (log)")
ax2.set_title("Dyrne — line of best fit: theme pervasiveness vs frequency\n(themes above the line punch above their spread)")
# label the most pervasive + the biggest residuals
import numpy as _np
resid = ylog - (a + b*x)
label_idx = set(_np.argsort(x)[-16:]) | set(_np.argsort(resid)[-8:]) | set(_np.argsort(resid)[:4])
for k in label_idx:
    ax2.annotate(allrows[k], (x[k], y[k]), fontsize=7, alpha=0.85)
ax2.legend()
fig2.tight_layout()
out2 = "scripts/analysis/lineoffit_spread_vs_freq.png"
fig2.savefig(out2, dpi=130); plt.close(fig2)

# ---- PNG 3: WHO-SHE-IS themes (personality / relational / character) ----
WHO_ROWS = ["host", "work", "seeker", "audience", "transparency", "partnership",
            "severe", "coldness", "cold", "alive", "presence", "warmth", "warm",
            "personality", "love", "wonder", "oath", "discipline", "practice",
            "test", "feedback", "real", "operative", "theatre", "cipher", "voice",
            "power", "witchtok", "revenue", "strategic", "wound", "grief"]
M3 = np.zeros((len(WHO_ROWS), len(collabels)))
for i, t in enumerate(WHO_ROWS):
    for j, c in enumerate(collabels):
        tk = col_tokens.get(c, 0)
        M3[i, j] = (col_theme[c][t] / tk * 1000) if tk else 0.0
fig3, ax3 = plt.subplots(figsize=(13, 12))
im3 = ax3.imshow(np.sqrt(M3), aspect="auto", cmap="inferno")
ax3.set_xticks(range(len(collabels))); ax3.set_xticklabels(collabels, rotation=45, ha="right", fontsize=9)
ax3.set_yticks(range(len(WHO_ROWS))); ax3.set_yticklabels(WHO_ROWS, fontsize=9)
ax3.set_title("Dyrne — WHO-SHE-IS heat-map: personality / relational / character themes x content-layer\n(density per 1000 tokens; sqrt scale)", fontsize=11)
for i in range(len(WHO_ROWS)):
    for j in range(len(collabels)):
        if M3[i, j] >= 1.0:
            ax3.text(j, i, f"{M3[i,j]:.0f}", ha="center", va="center",
                     color="white" if np.sqrt(M3[i, j]) < np.sqrt(M3).max()*0.6 else "black", fontsize=6)
fig3.colorbar(im3, ax=ax3, label="sqrt(density per 1000 tokens)")
fig3.tight_layout()
out3 = "scripts/analysis/heatmap_whoissheis_x_layers.png"
fig3.savefig(out3, dpi=130); plt.close(fig3)

# ---- ASCII heat map ----
blocks = " .:-=+*#%@"
mx = M.max()
print("\nTHEME HEAT-MAP  (rows=themes by pervasiveness, cols=content-layer, intensity=density/1000tok)\n")
hdr = "".join(c[:4].rjust(5) for c in collabels)
print(" " * 13 + hdr)
for i, t in enumerate(rows):
    cells = ""
    for j in range(len(collabels)):
        v = M[i, j] / mx if mx else 0
        cells += "  " + blocks[min(len(blocks)-1, int(v*(len(blocks)-1)))] + "  "
    print(f"{t[:12].ljust(12)} {cells}")
print(f"\nlegend low->high: '{blocks}'   (max density {mx:.0f}/1000tok)")
print(f"\nsaved: {out1}\n       {out2}")
