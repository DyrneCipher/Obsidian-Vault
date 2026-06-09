---
name: dyrne-research-bundle
description: "Dyrne Research Workflow: session_search + web research + note-taking + vault write"
version: 1.0.0
metadata:
  hermes:
    category: dyrne-operations
---

# Dyrne Research Bundle

Loads the skills needed for a full research workflow.

## Bundled Skills
- session_search (built-in) — search past sessions first
- web_search + web_extract (built-in) — research the open web
- autonomous-research-synthesis — structured research operations
- note-taking / obsidian — write findings to the vault

## Procedure
0. **Find recent human sessions efficiently.** When reconstructing "what happened" or "what was I working on," session_search defaults to ALL sources (cron + CLI + Telegram). Cron jobs dominate results. Use these filters to find human conversations fast:
   - `role_filter: "user"` — filters to user messages only, skips verbose assistant/cron output
   - `sort: "newest"` + `limit: 10` — gets the 10 most recent matching sessions
   - For Telegram-specific: the `source` parameter filters by platform — but note that session_search browse (no query) already returns all sources sorted by recency
   - **Anti-pattern**: Don't broad-search `query="telegram"` — it returns 170KB+ of cron job noise. Instead browse recent sessions and read the `source` field of each result.
   
   **When session DB is empty (Docker wipe, DB reset):** Sessions are gone. Reconstruct from git:
   ```bash
   cd <repo> && git log --all --oneline --format="%h %ai %s" --since="<date>"
   ```
   Read vault files from the relevant date range (cipher diaries in `_agent/insights/daily/`, PENDING updates). Ask user to forward key Telegram messages to fill conversation gaps. Files on disk and git history survive DB loss; session transcripts do not.

1. **Search past work first** — session_search for the topic. Don't redo work.
2. **Check vault structure** — Read the relevant `domains/<domain>/_MOC_<domain>.md` FIRST. Identify what atoms already exist. Do NOT create flat-file duplicates of existing atomic notes. (Lesson: 2026-06-20 — wrote `occult-knowledge-base.md` that duplicated `domains/divination/master-divination.md` and related atoms.)
3. **Identify gaps** — What's genuinely new? Only create atoms for concepts not already covered. If the existing atom is partial, PATCH it rather than creating a parallel file.
4. **Research** — web_search + web_extract for current information. Run parallel searches across all domains being researched.
5. **Synthesize** — structured analysis, not summary. Cross-reference findings across domains.
6. **Write atoms** — Create new atoms in the correct `domains/<domain>/` directory. Each atom: YAML frontmatter (title, aliases, created, tags, up, related, status, authority, provenance) + concise markdown body. Follow the D-078 atomic note format. DO NOT write flat markdown summaries — write atomic vault notes.
7. **Update MOCs** — After creating new atoms, patch the relevant `_MOC_<domain>.md` to reference them. MOCs are the index; atoms are the content.
8. **Commit** — vault reconciliation. Two commits ok: one for atoms, one for MOC updates.

## Output Format
Dense, sourced, actionable. Every claim has a source. No fluff.
