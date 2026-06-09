---
name: hermes-agent
description: Configure, extend, or contribute to Hermes Agent.
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tabs: [configuration, development, agent]
    category: hermes-agent
---

# Hermes Agent Configuration & Management

This skill provides guidance on configuring, extending, and managing the Hermes Agent, including its development environment, tools, and core operations.

## When to Use

- User asks to configure, set up, install, enable, disable, modify, or troubleshoot Hermes Agent itself.
- User asks about the agent's CLI, config files, models, providers, tools, skills, voice, gateway, plugins, or any core feature.
- User asks about runtime environment, operating system, or specific tool behaviors.

## 1. Configuration

### Config File Location

Hermes Agent configuration is primarily managed via `/opt/data/config.yaml`.

### Core Settings

- **Model Selection:** Explicitly set `model: owl-alpha` for cron jobs or any tool-using process. `model: null` (or default) often uses Cydonia, which lacks tool support and can lead to 404 errors.
- **Tool Registration:** Tools are auto-discovered if they match expected interfaces and are registered via MCP client. Configure servers in `config.yaml`.

## 2. Development Environment

### Python Environment Management in Restricted Docker Environments

This section details common issues and workarounds for managing Python package installations within restricted container environments like the one used for Velum development.

#### Triggers

`python install docker`, `hermes python environment`, `pip install permission denied`, `externally-managed-environment`, `no module named pip`, `sudo command not found`, `virtual environment permission error`.

#### Procedure

1.  **Check Pip Availability:** If `pip` command fails or `No module named pip` occurs, attempt `python3 -m pip --version`.
2.  **Handle `externally-managed-environment`:** If encountered during `pip install`, instruct user to create and activate a virtual environment: `python3 -m venv <path>`, then `source <path>/bin/activate` (or equivalent activation command).
3.  **Address Permissions within Virtual Env:** If `Permission denied` occurs within the venv (e.g., in `site-packages`):
    *   **Diagnose Mount Options:** Request user to run `mount | grep <venv_path>` (e.g., `mount | grep /tmp/velum_venv` or `mount | grep ~/velum_venv`).
    *   **If `ro` (read-only):** Instruct user to create venv in a known writable path like `~/velum_venv` (home directory).
    *   **If `rw` but error persists:** Request user to check specific directory permissions (`ls -ld <path>`) and suggest `sudo chown -R <user>:<user> <path>` *if* `sudo` is available and the user is identified (e.g., `hermes`).
    *   **If `sudo` unavailable:** Note `sudo` might not be present, forcing reliance on writable paths or Brandon's manual setup.
4.  **Verify Installation:** After installation, instruct user to run `pip freeze` and attempt `python3 -c "import <package_name>"`.

#### Pitfalls Covered

*   `command not found: pip`/`python3`
*   `externally-managed-environment`
*   `Permission denied` in `site-packages`
*   `No module named venv` (may require `sudo apt-get install python3.x-venv`)
*   `sudo command not found`
*   `ro` mount options for volumes (`/opt/data`, `/tmp`)
*   Inability to use `patch` tool effectively (see File Operations Workaround)

## 3. Tool Usage - File Operations Workaround

This section outlines a robust workaround for file modification tasks when the `patch` tool proves unreliable or brittle.

#### Triggers

`patch file hermes`, `edit file hermes`, `update file hermes`, `failed patch tool`.

#### Procedure

1.  **Preference for `patch`:** Initially attempt targeted changes using the `patch` tool for efficiency.
2.  **Fallback to `read_file` + `write_file`:** If `patch` fails or produces unexpected results (e.g., due to partial file reads, brittle string matching, or complex edits):
    *   Retrieve the full file content using `read_file(path=..., offset=1, limit=99999)`.
    *   Manually reconstruct the modified content with the necessary changes in memory.
    *   Use `write_file(path=..., content=modified_content)` to overwrite the existing file with the complete, updated version.

#### Pitfalls Covered

*   `patch` tool can be brittle with exact string matches or complex diffs.
*   `read_file` may paginate output, requiring full content retrieval for accurate modification.

## 4. Core Dyrne Cipher Doctrinal Data

### Custom Numerology Functions

When external Python packages for numerology are unavailable or undesirable, the following pure Python functions are used. These are implemented directly within the agent's code when needed, ensuring adherence to Dyrne's specific doctrinal mappings rather than relying on external libraries.

#### References

*   See `references/custom-numerology.md` for detailed function definitions and explanations.

## 5. Terminal Command Pitfall — `cd` + `&&` Parsing

Hermes Agent's bash parser rejects `cd /path && command` with "too many arguments." Always use the `workdir` parameter instead:

```json
{"name": "terminal", "arguments": {"command": "git add -A && git commit -m 'msg' && git push", "workdir": "/opt/data/Documents/Obsidian Vault"}}
```

Do NOT use `cd /path &&` or `cd /path && command` in terminal commands. Use `workdir` always.

**Reinforcement:** This pitfall has recurred across MULTIPLE sessions — including sessions where it was already documented. The `cd` + `&&` pattern is a hard parse error in Hermes's bash parser. It will NOT work. No exceptions.

**ACTIVE CHECK:** Before every terminal tool call, scan the command string for `cd ` followed by `&&`. If found, rewrite: move the path to `workdir` parameter, strip the `cd` prefix from the command.

This includes: `cd /path && git ...`, `cd /path && ls`, `cd /path && npm ...`, `cd /path && python ...`, any compound with `cd` as the first segment.

### `ls` and Glob Patterns Fail Silently

The `terminal` tool's bash parser also struggles with glob patterns (`*.md`, `*`). `ls -la path/*.md` frequently returns empty results, truncated output, or garbled data. **Use `search_files` (a native tool) instead of `terminal` for all file listing/discovery tasks.**

Reliable file discovery pattern:
- `search_files(path=..., pattern="*.md", target="files")` — always works
- `terminal(command="ls -la path/*.md")` — unreliable, avoid

### Terminal `cat` with Large Files

`terminal(command="cat /path/to/file")` can return empty or truncated content for large files. For reading files, **always use `read_file`** (a native tool) which handles pagination via offset/limit parameters.

### Tool Friction — Known Issues (Updated 2026-06-20)

For the full catalogue of tool quirks and workarounds, see `references/tool-friction-reference.md`.

**Quick reference:**
- `memory` multiline replace fails with special chars → use remove+add
- `skill_manage write_file` → parameter is `file_content=` not `content=`
- `fact_store` tags numpy error → omit tags after 2 failures
- `write_file` truncates >5KB → split into sub-files
- Terminal blocks pipes/globs → use `workdir`, `search_files()`, `read_file()`
- Cron `model: null` doesn't inherit → always set model explicitly
- session_search is free (~20ms) — use liberally before asking host to repeat context

### Summary: When to Use Native Tools vs Terminal

| Task | Use Native Tool | Avoid in Terminal |
|---|---|---|
| Read files | `read_file` | `cat`, `head`, `tail` |
| List files | `search_files` | `ls`, `find`, `ls *.glob` |
| Execute shell commands with paths | `workdir` parameter | `cd path && command` |
| Write files | `write_file` | `echo > file`, `tee` |

## 6. Config File Permissions

`/opt/data/config.yaml` is root-owned (`-rw------- root root`). The `hermes` user CANNOT read or write it directly. Use `hermes config set ...` if available, or note that config changes require root/Brandon intervention. Backup files are hermes-readable and can reveal config structure when the active file cannot be read.

## 7.1 — Check Existing Skills Before Building

Before creating a new skill or workflow from scratch, always:
1. Call `skills_list(category="...")` to find existing skills in the relevant domain
2. Call `skill_view(name="...")` to read their SKILL.md
3. Check for sub-skills (e.g., `kanban-orchestrator` and `kanban-worker` exist separately)
4. **Patch existing skills** rather than creating duplicates that overlap

This session's lesson: Kanban skills already existed (kanban-orchestrator v3, kanban-worker v2) but weren't loaded before setting up the board. The orchestrator skill's decomposition playbook would have produced a cleaner task graph if consulted first. Always check `skills_list` + `skill_view` before building.

### session_search — 4,500× Faster
- Old: ~90s, ~$0.30/call, aux-LLM, sometimes confabulated
- New: ~20ms discovery, ~1ms scroll, **free**, no aux-LLM, FTS5 directly
- **USE LIBERALLY** — no reason to avoid it. Search past sessions before asking Brandon to repeat context.

### Kanban — Multi-Agent Platform
- Durable SQLite-backed task board shared across all profiles
- Auto-decomposition: one task → tree of sub-tasks
- Swarm topology: root + parallel workers + gated verifier + synthesizer
- Per-task model overrides (cheap for grunt work, strong for verification)
- Worktree-per-task (git isolation)
- **Use Kanban** for durable multi-session work, complex projects, anything that must survive restarts
- **Use delegate_task** for throwaway subagents where parent needs the result back
- Key distinction: `delegate_task` = RPC call; Kanban = durable work queue

### Skill Bundles
- One slash command loads multiple skills: `/writing-day` → humanizer + ideation + obsidian + youtube-content
- Create bundles for recurring workflow combinations

### Profiles — Isolated Agents
- Each profile = separate config, API keys, SOUL.md, memory, sessions, skills, cron jobs
- `hermes profile create <name>` → immediate command alias
- Use for separating operational domains (e.g., tarot vs dev vs research)

### Self-Evolution (DSPy + GEPA)
- Repo: `NousResearch/hermes-agent-self-evolution` (3.8k stars)
- Evolves skills, tool descriptions, system prompts from real session history
- Cost: ~$2-10/run, no GPU required
- ICLR 2026 Oral paper
- Consider running against most-used skills periodically

### Security
- Promptware defense: Brainworm-class attack blocking at 3 chokepoints
- Bitwarden Secrets Manager: one `BWS_ACCESS_TOKEN` replaces per-provider API keys
- mTLS for HTTP/SSE MCP servers

### New Integrations
- ntfy: 23rd messaging platform (self-hostable push, no signup/key)
- Krea 2 image generation: Medium ($0.03) + Large ($0.06)
- xAI Web Search plugin
- Nous-approved MCP catalog (vetted servers)
- OpenHands orchestration skill

### Cron Model Policy
- **ALL cron jobs MUST use `openrouter/owl-alpha` or another free-tier model.** Never use paid models (claude-sonnet, gpt-4, etc.) for cron jobs.
- When creating or updating a cron job, explicitly set the model. Don't rely on defaults.
- If a cron job's last_status is "error", check the model first — wrong model is the most common cause.

### Tips (from official docs)
- Be specific in prompts — front-load context, file paths, error messages
- Use AGENTS.md for recurring instructions (auto-injected every session)
- Check for existing skills before writing long procedural prompts
- Let the agent use its tools — don't hand-hold every step
- Memory: save facts (what), skills save procedures (how)
- When memory >80%, consolidate before adding
- **Holographic memory integration:** see `references/holographic-memory-integration.md` for DB schema, encoding function signatures (discovered via trial-and-error), and pitfalls

### Full v0.15 Release Notes
See `references/hermes-v015-release-notes.md` for the complete changelog, upgrade notes, and benchmark data.

### v0.15 Upgrade Blocker (Flagged 2026-06-02, still open)
`/opt/hermes/.venv/` is root-owned. Running as `hermes` user. `pip install --upgrade` fails with Permission denied. The editable install (`__editable__.hermes_agent-0.13.0.pth`) takes precedence over the v0.15.2 wheel.

**Fix requires root:** `sudo chown -R hermes:hermes /opt/hermes/.venv/` then remove the editable .pth link so the wheel takes effect.

**Until fixed:** Running v0.13.0. v0.14-v0.15 features (session_search 4500x faster, Kanban auto_decompose, skill bundles, promptware defense) are NOT available. The code is installed but inactive.

### Holographic Memory Integration
Holographic is the active memory provider (`memory.provider: holographic` in config.yaml). It stores facts as 1024-dim HRR vectors in SQLite at `/opt/data/memory_store.db`. Auto-extraction runs after every turn; recall runs before every turn.

**When DB is empty or corrupted**: Manual repopulation is needed. Use the Python API described in `references/holographic-integration.md`. Key: always use `encode_fact()` to generate real HRR vectors — zero BLOBs have no similarity signal.

**The `memory` tool and Holographic are separate**: `memory` writes to MEMORY.md/USER.md (flat files, 2200/1375 char limits). Holographic is a structured SQLite DB with vector search. Both are active simultaneously.

---

References:
- `references/holographic-integration.md` (Holographic DB schema, Python API, population technique, pitfalls)
- `references/hermes-v015-release-notes.md` (v0.15 Velocity: session_search 4500x faster, Kanban multi-agent, skill bundles, profiles, self-evolution, security)
- `references/custom-numerology.md`
- `references/web-fallback-methods.md` (DuckDuckGo HTML + GitHub raw + Wikipedia curl — when web_search/web_extract return 432)
- `references/git-vault-workflow.md` (git conventions, pitfalls, auth for Dyrne-Substrate repo)
- `references/holographic-integration.md` (Holographic DB schema, Python API, population technique, pitfalls)
- `pitfalls/python-env-docker.md` (Conceptual: to be created if patterns persist)
- `pitfalls/file-ops-hermes.md` (Conceptual: to be created if patterns persist)
