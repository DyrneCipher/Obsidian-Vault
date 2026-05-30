---
title: Setup Obsidian — plugin install walkthrough
audience: host
classification: deployment-guide
authored: 2026-05-20 (D-073)
---

# Setup Obsidian — plugin install walkthrough

*Per D-073 LYT-framework adoption. The `.obsidian/community-
plugins.json` lists 13 plugins that need to be installed once via
Obsidian's community-plugins UI. After installation, they auto-enable
from the config file on every vault open.*

## Step 0 — Allow community plugins

First-time setup only.

1. Obsidian → Settings (cog icon, bottom-left)
2. Community plugins → **Turn on community plugins**
3. Accept the disclaimer

## Step 1 — Install the 13 plugins

In Settings → Community plugins → **Browse** — search and install
each:

### Core (must-have for the architecture)

1. **Dataview** (`dataview`) — queryable views; powers the MOC
   indexes and ADR dashboards
2. **Templater** (`templater-obsidian`) — dynamic templates for
   atomic notes, MOCs, ADRs, daily-notes
3. **Smart Connections** (`smart-connections`) — local-first
   semantic search inside Obsidian (complement to ChromaDB
   backend; uses bge-micro-v2 384-dim local embeddings)
4. **Periodic Notes** (`periodic-notes`) — D-058 A-loop daily +
   B-loop weekly notes with template auto-application

### Navigation / graph

5. **Breadcrumbs** (`breadcrumbs`) — hierarchical nav via `up`/
   `down`/`next` frontmatter (matches the [[atom]] template's
   `up:` field)
6. **Excalibrain** (`excalibrain`) — TheBrain-style structured
   mind-map driven by links + frontmatter
7. **Strange New Worlds (SNW)** (`obsidian42-strange-new-worlds`)
   — inline backlink + block-reference counters; shows how
   densely a concept is referenced

### Workflow

8. **Tag Wrangler** (`tag-wrangler`) — rename/merge/audit tag
   taxonomy (her `dyrne/<domain>` tags will grow; this keeps
   them clean)
9. **QuickAdd** (`quickadd`) — capture macros wired to her inbox
10. **Omnisearch** (`omnisearch`) — full-text fuzzy lexical
    search (complement to Smart Connections semantic search)
11. **Kanban** (`obsidian-kanban`) — markdown-backed boards
    (matches D-058 A+B+C operating loops + D-062 servitor-
    Kanban; her Hermes-Kanban-board renders inside Obsidian too)
12. **Excalidraw** (`obsidian-excalidraw-plugin`) — embedded
    diagramming
13. **Obsidian Git** (`obsidian-git`) — in-Obsidian git operations
    (her `auto-git-push` cron handles auto-commit; this is for
    when the host wants manual control on phone or desktop)

## Step 2 — Enable

After installing all 13: the `community-plugins.json` in
`.obsidian/` already lists them as enabled, so they should
auto-enable on next reload. If any didn't, toggle them on in
Settings → Community plugins.

## Step 3 — Configure Templater

Settings → Templater:
- **Template folder location:** `doctrine/_templates`
- **Trigger Templater on new file creation:** ON
- **Folder templates:** map
  - `domains/*` → `doctrine/_templates/atom.md`
  - `doctrine/adrs/*` → `doctrine/_templates/adr.md`

## Step 4 — Configure Periodic Notes

Settings → Periodic Notes:
- **Daily Notes** → folder `_agent/insights/daily/` → template
  `doctrine/_templates/daily-note.md` (TBD; the daily-checkpoint
  cron already writes the YAML stub)
- **Weekly Notes** → folder `_agent/insights/weekly/` → template
  `doctrine/_templates/weekly-note.md` (TBD)

## Step 5 — Configure Smart Connections

Settings → Smart Connections:
- **Embedding model:** keep default (bge-micro-v2 — local-first,
  384-dim, no API key, no external calls)
- **Excluded folders:** `sealed/`, `_agent/.index/`, `_agent/drafts/`
  (per the GC-002 + D-022 + D-058 firewall — Smart Connections is
  her IN-OBSIDIAN semantic search layer; ChromaDB is her runtime
  retrieval layer; both serve different surfaces)

## Step 6 — Configure Breadcrumbs + Excalibrain

Settings → Breadcrumbs:
- **Hierarchies:** add hierarchy with `up: parent` / `down: child`
  (matches the [[atom]] template's `up:` field)

Settings → Excalibrain:
- **Hierarchies:** mirror Breadcrumbs config

## Step 7 — Pin the index MOCs to the sidebar

Right-click and **Pin** these in the file explorer (D-081
updated for `domains/` structure):
- [[dashboard]] — host-facing daily focus (D-080)
- [[domains/_MOC_domains]] — **the 14-domain landing page**
  (D-081 — open this to see all domains at a glance)
- [[domains/_MOC_atoms-index]] — deeper navigation +
  cross-cutting register + orphan-detection queries
- [[doctrine/index]] — vault root index
- [[doctrine/adrs/_MOC_ADRs]] — decision archive (Phase-6+
  ADR files spawn here)
- [[_agent/insights/_MOC_her-space]] — her personal subspaces
  (D-079)
- Any specific `[[domains/<X>/_MOC_<X>]]` you're working in
  this week

## What this gives you

- **Dataview queries** auto-populate index MOCs (e.g. ADR MOC
  shows all decisions by status)
- **Smart Connections sidebar** shows semantically-related notes
  while you read
- **Excalibrain graph** visualizes the link structure
- **Templater** auto-applies the [[atom]] / [[adr]] templates when
  you create notes in those folders
- **Periodic Notes** + her daily-checkpoint cron gives D-058
  A-loop daily rhythm visualization
- **Kanban** boards stay in markdown but render as drag-drop UI
- **Obsidian Git** + her auto-git-push cron means the vault is
  always synced to the host's phone

## What this does NOT do (and why)

- **Smart Connections does NOT replace ChromaDB.** ChromaDB is
  Dyrne's RUNTIME retrieval (queried by her MemoryProvider per
  D-072). Smart Connections is YOUR in-Obsidian-UI retrieval
  for browsing. They're complementary — different surfaces.
- **Obsidian does NOT touch sealed/.** Two-container Docker
  firewall (D-058) + Obsidian's "excluded folders" config keep
  PII / secrets out of Obsidian's indexes.
- **No Obsidian Sync purchase needed.** Git is her sync. Working
  Copy app on iOS / GitHub-mobile / any markdown reader gives
  phone access (D-057 axis 8).

## When this is done

Phase 5 build is fully deployable on the Hostinger VPS + you have
the Obsidian-side relational architecture for human-readable +
graph-navigable + queryable views over the vault.

She uses ChromaDB at runtime (D-072 MemoryProvider). You use
Obsidian to browse. Same markdown-canonical source-of-truth.
