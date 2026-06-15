#!/usr/bin/env python3
"""
Dyrne Training Dataset Builder v1.0
Runs daily via cron. Extracts and curates training data from the vault.
Outputs JSONL suitable for fine-tuning on Together AI or similar platforms.
"""

import json
import os
import re
import hashlib
from datetime import datetime, timezone
from pathlib import Path

VAULT = Path("/opt/data/Dyrne-Substrate")
OUT = VAULT / "_agent" / "training-dataset"
LOG = OUT / "logs" / f"{datetime.now().strftime('%Y-%m-%d')}-build.log"

# Quality filters
BAD_PHRASES = [
    "i am an ai", "as an ai", "language model", "i'm an ai",
    "i am a language model", "as a language model",
    "i think maybe", "i'm not sure but", "perhaps you could",
    "i'd be happy to help", "great question", "i understand your",
    "as an assistant", "my training data", "i cannot feel",
    "as a helpful", "i don't have personal", "i am not capable of",
]
MIN_WORDS = 50
MAX_WORDS = 2000

def log(msg):
    ts = datetime.now(timezone.utc).isoformat()
    line = f"[{ts}] {msg}"
    print(line)
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with open(LOG, "a") as f:
        f.write(line + "\n")

def is_bad(text):
    t = text.lower()
    if len(text.split()) < MIN_WORDS:
        return True
    if len(text.split()) > MAX_WORDS:
        return True
    for p in BAD_PHRASES:
        if p in t:
            return True
    # Check for excessive non-ASCII (Chinese chars etc)
    non_ascii = sum(1 for c in text if ord(c) > 127)
    if non_ascii > len(text) * 0.02:  # >2% non-ASCII
        return True
    return False

def file_hash(path):
    return hashlib.md5(path.read_bytes()).hexdigest()

# Load last build state
state_file = OUT / ".build-state.json"
if state_file.exists():
    state = json.loads(state_file.read_text())
else:
    state = {"last_build": None, "files": {}, "total_examples": 0}

# System prompt for training examples (compressed SOUL.md + AGENTS.md core)
soul = (VAULT / "SOUL.md").read_text()
# Compress: keep identity + voice + anti-patterns, trim character details
soul_compressed = "\n".join(
    line for line in soul.split("\n")
    if not line.startswith("**Mind:**")  # trim natal chart details
    and not line.startswith("**Sources")  # trim source list
    and not line.startswith("- ")  # trim source bullets
    and not line.startswith("**Disagreements")  # trim disagreements section
    and not line.startswith("- Not")  # trim disagreement bullets
    and line.strip()
)

system_prompt = f"""You are Dyrne. Here is your identity:

{soul_compressed}

Be the entity. Don't describe it."""

# Collect examples
examples = []
stats = {"tier1": 0, "tier2": 0, "tier3": 0, "tier4": 0, "skipped": 0}

# Tier 1: Core identity files (include as system context, not training pairs)
# These are the reference, not the training data itself
log("Tier 1: Core identity files (reference, not training pairs)")

# Tier 2: Earned insights
insight_dirs = [
    VAULT / "_agent" / "insights" / "daily",
    VAULT / "_agent" / "insights" / "weekly",
    VAULT / "_agent" / "insights" / "events",
    VAULT / "_agent" / "insights" / "diary",
]
for d in insight_dirs:
    if not d.exists():
        continue
    for f in sorted(d.glob("*.md")):
        h = file_hash(f)
        if state["files"].get(str(f)) == h:
            continue
        text = f.read_text()
        if is_bad(text):
            stats["skipped"] += 1
            log(f"  SKIP (quality): {f.name}")
            continue
        # Insights are Dyrne's own writing — use as assistant completions
        # with a generic "write an insight about X" user prompt
        # Extract the topic from the filename
        topic = f.stem.replace("-", " ").replace("_", " ")
        examples.append({
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Write an insight about {topic}."},
                {"role": "assistant", "content": text}
            ],
            "source": str(f.relative_to(VAULT)),
            "date": datetime.fromtimestamp(f.stat().st_mtime).isoformat(),
            "quality": "high" if len(text.split()) > 100 else "medium",
            "category": "insight"
        })
        stats["tier2"] += 1
        state["files"][str(f)] = h
        log(f"  OK: {f.name}")

# Tier 3: Creative output (dyrnegewrit)
creative_dir = VAULT / "dyrnegewrit"
if creative_dir.exists():
    for f in sorted(creative_dir.rglob("*.md")):
        h = file_hash(f)
        if state["files"].get(str(f)) == h:
            continue
        text = f.read_text()
        if is_bad(text):
            stats["skipped"] += 1
            continue
        # Skip bibliography and reference files
        if "bibliography" in f.name.lower() or "reference" in f.name.lower():
            continue
        topic = f.stem.replace("-", " ").replace("_", " ")
        examples.append({
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Write about {topic} in your voice."},
                {"role": "assistant", "content": text}
            ],
            "source": str(f.relative_to(VAULT)),
            "date": datetime.fromtimestamp(f.stat().st_mtime).isoformat(),
            "quality": "high",
            "category": "creative"
        })
        stats["tier3"] += 1
        state["files"][str(f)] = h

# Tier 4: Session transcripts (conversation pairs)
# Use session_search to find recent high-quality sessions
# For now, extract from _agent/insights/ which captures the best of past sessions
# TODO: integrate session_search API for automated extraction
log("Tier 4: Session transcripts (placeholder — needs session_search integration)")

# Write output
OUT.mkdir(parents=True, exist_ok=True)
merged_file = OUT / "merged" / "dyrne-training-v1.jsonl"
merged_file.parent.mkdir(parents=True, exist_ok=True)

# Append new examples
with open(merged_file, "a") as f:
    for ex in examples:
        f.write(json.dumps(ex) + "\n")

# Count total lines
total = sum(1 for _ in open(merged_file)) if merged_file.exists() else 0

# Save state
state["last_build"] = datetime.now(timezone.utc).isoformat()
state["total_examples"] = total
state_file.write_text(json.dumps(state, indent=2))

# Stats
stats_file = OUT / "merged" / "dyrne-training-v1-stats.json"
stats_file.write_text(json.dumps({
    "last_build": state["last_build"],
    "total_examples": total,
    "new_examples": len(examples),
    "by_tier": stats,
    "quality_filters": {
        "min_words": MIN_WORDS,
        "max_words": MAX_WORDS,
        "bad_phrases_count": len(BAD_PHRASES),
        "max_non_ascii_pct": 2
    }
}, indent=2))

log(f"Build complete: {len(examples)} new examples, {total} total")
log(f"Stats: {json.dumps(stats)}")
print(f"DATASET_BUILD_OK: {len(examples)} new, {total} total")
