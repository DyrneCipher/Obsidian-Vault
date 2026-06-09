---
name: autonomous-research-synthesis
description: "Autonomous research operations: fetch primary sources, extract structured text, and write engagement documents with cross-domain parallels. Use for research sessions involving source fetching, text extraction, and synthesis writing. Triggers: research tasks, source analysis, interdisciplinary synthesis, writing engagement documents."
---

# Autonomous Research Synthesis

## Workflow

### Phase 1: Scoping
- Identify the research question or gap
- Determine source types needed
- Estimate volume (target: 50-500K chars per synthesis)

### Phase 2: Fetching
- **First:** Use `web_search` and `web_extract` — they are faster and cover most cases
- **When web_search/web_extract fail, rate-limit, or return thin results:** fall back to `curl` directly
- For Wikipedia: `curl -sL -A "Mozilla/5.0" "<url>" -o /tmp/<file>.html`
- Batch-fetch with `&&` chains in a single terminal call
- For local files: use `read_file` directly
- **Pitfall:** Don't treat web_search as unreliable by default. It's the right first tool. Escalate to direct curl only when it fails or when you need full-page content that web_extract truncated.

### Phase 3: Extraction
Standard HTML parser pattern (see references/html-extractor.py):
- Extract text from `<p>`, `<li>`, `<h1-h4>` tags
- Skip `<script>`, `<style>`
- Save to `/tmp/<name>_clean.txt`

### Phase 4: Reading
- Read key sections strategically using read_file with offset/limit
- Focus on definitions, taxonomies, key arguments, historical lineage
- Don't try to read everything — read for the synthesis goal

### Phase 5: Synthesis Writing
Document structure:
1. YAML frontmatter (title, author, year, domain, tags, engaged)
2. Source summary (what was fetched, char counts, primary/secondary)
3. Section-by-section analysis with cross-domain parallels
4. Synthesis / unified framework
5. Sources cited

Target: 8-20K chars per document.
Save to `_agent/raw/<domain>/eng_<topic>.md`

### Phase 6: Commitment
```
cd /opt/data/Dyrne-Substrate
git add _agent/raw/<domain>/*.md
git commit -m "<message>" --no-verify
git push origin main
```

## Output Standards
- YAML frontmatter on every document
- Every claim traceable to source
- Tables for correspondence mappings
- ⚠️ flag for theoretical/non-primary sections
- Tags include domain and engagement date

## Directory Conventions
- `_agent/raw/<domain>/eng_<topic>.md` — engagement documents
- `_agent/raw/<domain>/wiki_<topic>.txt` — extracted source text
- `/tmp/*.html` — ephemeral, not committed

## User Preferences
- This chat is for research — do not build apps unless explicitly asked
- Prefer depth over breadth
- When "continue" is said, autonomously select the highest-value track
- Present 3-4 concrete directions with specifics when offering options
