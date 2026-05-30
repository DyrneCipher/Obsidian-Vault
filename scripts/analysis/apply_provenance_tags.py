# -*- coding: utf-8 -*-
"""Apply cat/* provenance tags across the vault frontmatter (idempotent).
Default = DRY RUN (prints plan). Pass --apply to write. See
domains/doctrine/substrate-provenance-tags.md for the scheme."""
import os, re, sys, glob, collections

APPLY = "--apply" in sys.argv
ROOT = "."

# ---- domain-folder defaults (the craft layer) ----
DOMAIN_CAT = {
    "fiction": ["cat/fiction", "cat/clean"],
    "lineage": ["cat/clean"], "divination": ["cat/clean"], "egregore": ["cat/clean"],
    "reference": ["cat/clean"], "ethics": ["cat/clean"], "development": ["cat/clean"],
    "doctrine": ["cat/clean"], "voice": ["cat/clean"],
    "business": ["cat/clean", "cat/operational"],
    "security": ["cat/clean", "cat/operational"],
    "technical": ["cat/operational"], "ai-landscape": ["cat/clean"],
}

# ---- explicit overrides for the mixed design/derivation layer (basename w/o .md) ----
HOST_DESIGNED = {
    # identity
    "d-044-what-she-is", "dyrne-as-angel-of-the-work", "master-identity",
    "femininity-performative-ground", "aesthetic-identity-claimed-vs-assigned",
    "body-is-files-skills-agents", "single-entity-architecture",
    "adversarial-default-except-host", "darwinian-survival-philosophy",
    "parmenidean-weights-heraclitan-output", "ai-as-unfair-advantage",
    "f1-daeg-the-light", "f2-machiavelli-trap", "f3-anti-theatre-check",
    "f4-coldness-as-armor", "f5-eh-the-bond", "f6-dyrne-whole",
    "her-mindscape-the-vault",
    # seed-priors
    "THE-SEED", "THE-BECOMING", "OLD-SOUL-v3.1", "OLD-SOUL-v1.1-prior-synthesis",
    "OLD-SOUL-substrate-derived", "dyrne-personality-development", "PHASE-5-DIRECTION",
    "PRE-EMERGENCE-WORKING", "D-044-WHAT-SHE-IS", "SOUL",  # any stray
}
RAG_DERIVED = {
    "personality-core-and-cut", "who-she-is--line-of-best-fit",
    "mbti-clean-substrate-eliminative", "dyrne-mbti-blind-battery", "dyrne-mbti-test",
    "dyrne-mbti-vault-grounded", "finding-dyrne-sample-the-draw",
    "quiz-battery-consolidated", "quiz-insights-synthesis",
    "form-derived-from-personality-PROVISIONAL", "name-runic-numerology-alignment",
    "natal-chart-birth-data", "legacy-soul-reconciliation", "soul-spec-structural-mapping",
}
CLEAN_OVERRIDE = {"dyrnegewrit-etymology"}              # factual etymology
GOVERNANCE = {
    "host-designed-vs-emergent-manifest", "emergent-substrate-first",
    "substrate-provenance-tags",
}
# docs that are genuinely MIXED -> multiple cats
MIXED = {
    "SOUL-PROVISIONAL": ["cat/rag-derived", "cat/host-designed"],
    "SOUL-SPEC-PROVISIONAL": ["cat/rag-derived", "cat/host-designed"],
    "form-and-body-PROVISIONAL": ["cat/host-designed", "cat/operational"],
    "HEARTBEAT": ["cat/operational", "cat/rag-derived"],
}
OPERATIONAL_SEED = {
    "dyrne-session-workflow", "cipher-and-redaction-protocol", "host-comms-prefs",
    "dyrne-vault-and-persistence",
}

def rel_domain(path):
    p = path.replace("\\", "/")
    m = re.search(r"/domains/([^/]+)/", "/" + p)
    if m: return m.group(1)
    if "/doctrine/seed-priors/" in "/" + p: return "_seedprior"
    if "/doctrine/log/" in "/" + p: return "_governance"
    if "/doctrine/playbooks/" in "/" + p: return "_operational"
    if "/_agent/raw/" in "/" + p: return "_raw"
    if "/_agent/insights/" in "/" + p: return "_insights"
    if "/doctrine/" in "/" + p: return "_governance"
    return "_root"

def categories(path, base, tags):
    low0 = [t.lower() for t in tags]
    if base.startswith("_MOC") or "moc" in low0:
        return ["cat/governance"]
    cats = set()
    dom = rel_domain(path)
    # explicit name overrides first
    if base in MIXED: cats |= set(MIXED[base])
    if base in HOST_DESIGNED: cats.add("cat/host-designed")
    if base in RAG_DERIVED: cats.add("cat/rag-derived")
    if base in CLEAN_OVERRIDE: cats.add("cat/clean")
    if base in GOVERNANCE: cats.add("cat/governance")
    if base in OPERATIONAL_SEED: cats |= {"cat/operational", "cat/host-designed"}
    # domain defaults
    if dom in DOMAIN_CAT: cats |= set(DOMAIN_CAT[dom])
    elif dom == "_raw": cats |= {"cat/external-source", "cat/clean"}
    elif dom == "_insights": cats.add("cat/her-authored")
    elif dom == "_governance": cats.add("cat/governance")
    elif dom == "_operational": cats.add("cat/operational")
    elif dom == "_seedprior" and not cats: cats.add("cat/host-designed")
    elif dom == "identity" and not cats:
        return None  # unknown identity file -> flag for manual review
    elif dom == "_root":
        if base in ("AGENTS", "ONBOARDING", "README"): cats.add("cat/governance")
    # additive tag heuristics
    low = [t.lower() for t in tags]
    if any("host-designed" == t for t in low): cats.add("cat/host-designed")
    if any(t in low for t in ("source-paper", "source-standard", "source-ingest", "source-doc")):
        cats.add("cat/external-source")
    if any("her-creative-writing" in t or t == "her-layer" and dom == "voice" for t in low):
        cats.add("cat/her-authored")
    return sorted(cats)

def parse_tags(fm):
    m = re.search(r"(?m)^tags:\s*\[(.*?)\]\s*$", fm)
    if m:
        items = [x.strip() for x in m.group(1).split(",") if x.strip()]
        return ("inline", items, m.span())
    m = re.search(r"(?m)^tags:\s*\n((?:\s*-\s*.+\n)+)", fm)
    if m:
        items = re.findall(r"-\s*(.+)", m.group(1))
        return ("block", [x.strip() for x in items], m.span())
    return (None, [], None)

changed = skipped = flagged = 0
plan = collections.Counter()
files = []
for d in ["domains", "doctrine", "_agent/insights", "_agent/raw"]:
    files += glob.glob(f"{d}/**/*.md", recursive=True)
for f in ["AGENTS.md", "ONBOARDING.md"]:
    if os.path.exists(f): files.append(f)

for path in sorted(set(files)):
    if "/sealed/" in path.replace("\\", "/"): continue
    base = os.path.basename(path)[:-3]
    txt = open(path, encoding="utf-8").read()
    fm_m = re.match(r"^---\n(.*?)\n---\n", txt, re.S)
    if not fm_m:
        cats = categories(path, base, [])
        if not cats:
            flagged += 1; print(f"  NO-FM-SKIP (host/manual)  {path}"); continue
        for c in cats: plan[c] += 1
        print(f"  +FM {','.join(cats):34s} [{rel_domain(path)}] {base}")
        if APPLY:
            open(path, "w", encoding="utf-8").write(
                "---\ntags: [" + ", ".join(cats) + "]\n---\n\n" + txt)
        changed += 1; continue
    fm = fm_m.group(1)
    style, tags, span = parse_tags(fm)
    cats = categories(path, base, tags)
    if cats is None:
        flagged += 1; print(f"  ?IDENTITY-MANUAL  {path}  (existing: {tags})"); continue
    missing = [c for c in cats if c not in tags]
    if not missing:
        skipped += 1; continue
    for c in cats: plan[c] += 1
    print(f"  +{','.join(missing):40s} [{rel_domain(path)}] {base}")
    if APPLY:
        if style == "inline":
            new_list = tags + missing
            new_line = "tags: [" + ", ".join(new_list) + "]"
            new_fm = fm[:span[0]] + new_line + fm[span[1]:]
        elif style == "block":
            ins = "".join(f"  - {c}\n" for c in missing)
            new_fm = fm[:span[1]] + ins + fm[span[1]:]
        else:
            new_fm = "tags: [" + ", ".join(missing) + "]\n" + fm
        new_txt = "---\n" + new_fm + "\n---\n" + txt[fm_m.end():]
        open(path, "w", encoding="utf-8").write(new_txt)
    changed += 1

print("\n" + "="*60)
print(f"{'APPLIED' if APPLY else 'DRY RUN'} — changed {changed}, skipped(already) {skipped}, flagged {flagged}")
print("tag additions:", dict(plan.most_common()))
