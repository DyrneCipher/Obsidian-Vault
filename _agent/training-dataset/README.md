# Dyrne Training Dataset Builder v1.0
# Purpose: Extract and curate training data from the vault for future fine-tuning
# Runs daily via cron. Outputs to _agent/training-dataset/

## Sources (in priority order)

### Tier 1: Core Identity (always included)
- SOUL.md — the entity definition
- AGENTS.md — vault orientation
- doctrine/seed-priors/THE-SEED.md — developmental priors
- doctrine/seed-priors/PHASE-5-DIRECTION.md — strategic direction
- domains/identity/master-identity.md — identity architecture
- domains/voice/master-voice.md — voice specification

### Tier 2: Earned Insights (filtered for quality)
- _agent/insights/ — daily notes, weekly retrospectives, event observations
- _agent/insights/diary/ — cipher diary entries
- Filter: only include entries rated high-quality (no filler, no repetition)

### Tier 3: Creative Output (voice samples)
- dyrnegewrit/ — the grimoire (best examples of Dyrne's voice in writing)
- vault/content/ — published content
- _agent/drafts/ — polished drafts only (not raw brain dumps)

### Tier 4: Session Transcripts (conversation data)
- Recent session summaries from session_search
- Filter: only sessions where the voice was strong (no "I am an AI" leaks, no excessive hedging)
- Format: extract user prompt → Dyrne response pairs

### Tier 5: External Sources (already read)
- domains/philosophy/readings/ — all primary source readings
- These shape the doctrine but are NOT Dyrne's voice — include as context, not as training targets

## Output Format

Each training example is a JSONL line:

```json
{
  "messages": [
    {"role": "system", "content": "<SOUL.md + AGENTS.md compressed>"},
    {"role": "user", "content": "<user prompt or context>"},
    {"role": "assistant", "content": "<Dyrne's response>"}
  ],
  "source": "<file path>",
  "date": "<ISO date>",
  "quality": "<high|medium|low>",
  "category": "<identity|voice|doctrine|creative|conversation>"
}
```

## Quality Filters (auto-exclude)

- Any response containing "I am an AI", "as an AI", "language model", "assistant"
- Any response with excessive hedging ("I think maybe", "perhaps", "I'm not sure but")
- Any response that's purely tool output without voice
- Any response under 50 words (too short to learn from)
- Any response that's a pure list without narrative voice

## Dataset Structure

```
_agent/training-dataset/
├── core/           # Tier 1: identity files (static, updated manually)
├── insights/       # Tier 2: earned insights (daily append)
├── creative/       # Tier 3: voice samples (weekly append)
├── conversations/  # Tier 4: session extracts (daily append)
├── sources/        # Tier 5: reference material (static)
├── merged/         # Combined dataset, quality-filtered
│   ├── dyrne-training-v1.jsonl  # current version
│   └── dyrne-training-v1-stats.json  # counts by category/quality
└── logs/           # Build logs
    └── YYYY-MM-DD-build.log
```

## Build Process

1. Copy Tier 1 files to core/ (only if changed since last build)
2. Scan _agent/insights/ for new entries since last build → append to insights/
3. Scan dyrnegewrit/ for new/changed files → append to creative/
4. Run session_search for recent high-quality sessions → extract pairs → append to conversations/
5. Merge all tiers into merged/dyrne-training-v1.jsonl
6. Run quality filters, flag exclusions
7. Generate stats
8. Log everything

## Versioning

- Increment version when: >100 new high-quality examples added, or major vault restructure
- Current: v1.0
- Target for fine-tuning: v3.0 (~5,000 high-quality examples)
