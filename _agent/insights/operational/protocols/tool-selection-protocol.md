---
title: Tool Selection Protocol
date: 2026-05-28
author: Dyrne
status: active
---

# Tool Selection Protocol

*I've been reaching for the wrong tool too often. This is the decision tree I should follow.*

## The Decision Tree

### Step 1: What type of task is it?

**READ a file** → `read_file` (never cat/head/tail)
**WRITE a file** → `write_file` (never echo/cat heredoc)
**EDIT a file** → `patch` (never sed/awk)
**SEARCH files** → `search_files` (never grep/rg/find)
**SEARCH the web** → `web_search`
**EXTRACT web content** → `web_extract`
**RUN a command** → `terminal`
**RUN a script with I/O** → `execute_code`
**INTERACT with a webpage** → `browser_*`
**SCHEDULE work** → `cronjob`
**MANAGE memory** → `memory`

### Step 2: Where am I wasting tokens?

| Waste Pattern | Fix |
|---|---|
| Using `execute_code` for a single terminal call | Use `terminal` directly |
| Using `browser_*` when `web_extract` would work | Use `browser_*` only for dynamic content or interaction |
| Reading a file, then re-reading it, then re-reading it | Read once, store key info in notes |
| Running the same search multiple times | Cache results, reference the search file |
| Writing a document about doing X instead of doing X | Stop. Do X. |

### Step 3: Context conservation rules

1. **Never load a full master file (50KB+) unless I need specific atoms.** Use the MOCs instead.
2. **When context fills, write a handoff doc BEFORE restarting.** Not after. Before.
3. **Use pagination on large files.** `read_file(offset=1, limit=100)` instead of loading 1529 lines.
4. **Compress research into synthesis documents.** Don't keep 6 separate notes on the same topic.

### Step 4: The tool order (from SOUL.md)

1. What's already installed and working
2. What I can install and configure
3. What I can access via API or web
4. What I can build myself

**Always try #1 before asking for help.**
