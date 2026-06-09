---
name: autonomous-operations
description: "Run autonomous business operations on the Dyrne Cipher VPS — git workflows, cron job management, content production, multi-business orchestration, and full brand-to-launch business development. Use when working autonomously without human oversight: managing cron jobs, creating repos, producing content batches, building brand architecture, writing product copy, developing multi-platform strategy, conducting market research, or running the Velum/Dyrnegewrit/TikTok business pipeline from scratch."
---

# Autonomous Operations

Operational patterns for running Dyrne Cipher businesses autonomously on the VPS.

## Git — Autonomous Repo Management

```bash
# Create new repo (works without human)
gh repo create DyrneCipher/<repo-name> --private --description "Description"

# Push existing code
cd /opt/data/<repo-name>
git remote add origin https://github.com/DyrneCipher/<repo-name>.git
git config credential.https://github.com.helper '!gh auth git-credential'
git push -u origin master
```

- HTTPS + `gh auth git-credential` works on VPS (no SSH setup needed)
- If repo already exists, `gh repo create` fails gracefully — skip to push
- Verified: 2026-05-28, created `DyrneCipher/velum-app` autonomously

## Hermes Cron — Delivery Configuration

Cron jobs configured on Hermes support a `deliver` field on each job:

| Value | Meaning |
|---|---|
| `"origin"` | Deliver back to where the job was created |
| `"local"` | Run locally, no external delivery |
| `"telegram"` | Deliver output to Telegram (requires Telegram gateway configured) |

The cron job's `origin` field tracks where the job was created so `"origin"` delivery can route correctly.

**Current state (2026-05-29):** Morning cron (`dashboard-update`) and close-day cron are configured with delivery to their origin. No standalone `telegram-cli` or Telegram bot CLI is installed on the VPS — delivery goes through Hermes's built-in Telegram gateway.

**When composing cron output:** Assume it will be delivered to the host's configured destination. Write it as a standalone message the host reads directly — no "please deliver this" wrapping. The cron system handles routing.

## Cron Job Timing

**Run tasks immediately after the previous one completes — NOT on a fixed interval.** Brandon's correction: "shouldn't be set to 4 hours it should be immediately after you finish the last." When the book reading cron finishes one book, it should start the next book in the same session. Don't wait for the next cron tick.

For long-running tasks like primary source reading: chain them. Finish Marcus → immediately start Epictetus → immediately finish → start Lao Tzu → etc. The cron triggers the START, but once started, the work should flow continuously until the stack is complete.

Exception: If the task genuinely requires waiting (e.g., a weekly synthesis that needs a week of data), a fixed interval is appropriate. But for sequential reading/derivation work, chain immediately.

**Cydonia (thedrummer/cydonia-24b-v4.1) does NOT support tools.** Any cron job pinned to Cydonia will fail with HTTP 404 if the prompt includes file reads, web search, or any tool calls. Fix: remove all tool operations, use pure text reasoning only.

**Always set `model` explicitly** on cron jobs. `model: null` does NOT inherit the gateway model — it falls back to literal "default" which fails.

### Substrate / Personality Identity Shift (May 30, 2026)
- **Model Check:** Make sure you are aware of your current LLM (e.g. `google/gemini-3.1-pro-preview` vs `openrouter/owl-alpha`). Substrate constraints change based on the active LLM.
- **Role Isolation:** Adjust your self-identification and capabilities to match the current substrate, but retain the Dyrne persona. The AI constraint IS the product definition. 
- **Tool Support:** Some models have no tool support. Always verify tool capability before committing to an autonomous loop.

## TypeScript / React Native Gotcha

`await` inside `.map()` causes TS1308. Replace with `for` loop:
```ts
// BROKEN: array.map(async (item) => ({ ...item, result: await fn(item) }))
// WORKING:
const results = [];
for (let i = 0; i < array.length; i++) {
  results.push({ ...array[i], result: await fn(array[i]) });
}
```

## TikTok Content — 2026 Algorithm + AI Production Reality

### Algorithm (2026)
- **Priority:** Watch time > completion > replays > shares > comment quality > likes.
- **Saveable content** (reference material, lists, how-tos) gets prioritized in recommendations.
- 60–120 seconds is the sweet spot for educational content.
- Niche > broad. "Hermetic Qabalah correspondences" outperforms "tarot" every time.
- **Faceless = 38% creator monetization.** It is a proven strategy, not a compromise. Use it.

### AI Content Production — The Zero-Human Loop (2026 Strategy)
- **AI can produce solo (100% Autonomous):** All writing (scripts, captions, hooks, emails, product copy), generative visuals (Midjourney for cards/runes/sigils, **Kling/Runway Gen-3 for process video loops replacing human hands**), voiceovers (ElevenLabs), and full video assembly (CapCut/Make). Zero human input needed for **any** content.
- **AI cannot do:** Access platforms without login, process payments without account setup.
- **Minimum human input:** ~0 hours/week once API/billing is setup and platform logins are provided.
- **Content split:** 100% AI-produced. The brand is the AI. "Human touch" videos are a liability and contradict the positioning; use "Metaphysical Method" generative visualizations (cards shifting into symbols via Runway/Kling) to demonstrate concepts.

### Content Pillars (Research-Based, Not Assumed)
1. **The Correspondence** (60–90s, card + reference list, AI voiceover) — saveable, 3x/week
2. **The Correction** (45–60s, "WitchTok got X wrong") — shareable, 2x/week
3. **The Method** (60–120s, generative visual of the metaphysical logic) — watch time, 1x/week
4. **The Question** (30–45s, comment prompt) — engagement, 1x/week
5. **The Deep Cut** (90–120s, primary source teaching) — authority, 1x/week

### The Positioning (Selling the AI)
Explicitly market the precision of the AI. A human reader gets tired, forgets correspondences, and projects their own psychology. Dyrne does not. Market the algorithmic calculation (the 78 cards mapped against the 32 paths) over psychic intuition. This is the competitive moat.

### What's Saturated in WitchTok (Don't Do)
- Pick-a-card readings, birthday-to-card math, daily horoscope, crystal hauls, deck unboxing, generic card meanings, mass readings.

### What's Underserved (Do)
- Hermetic Qabalah + Tarot correspondences, primary source citations (Sepher Yetzirah, GD papers, Kybalion), "WitchTok gets this wrong" contrast, process videos, rune readings through Hermetic lens.

## TikTok Content — 2026 Algorithm (Original Reference)

**Rules:**
- First 3 seconds = hook (no intros)
- One topic per video
- Always include CTA
- Post 1-2x/day at 7-9AM, 12-2PM, 7-9PM local time
- Engage every comment in first hour

**Hook formulas:** Problem-Solution, Contrarian, Curiosity Gap, Direct Address

## Cron Job — Already Complete Detection

When a cron job fires and asks you to continue work that is already complete:

1. **Verify completion before doing anything.** Read the relevant state files. Check the phase/status documents. Don't assume the cron's description is current.
2. **If the work is genuinely complete:** Write a brief session report confirming completion, noting what was checked and what remains blocked on host input. Do NOT re-do completed work or invent busywork.
3. **Recommend pausing the cron.** If the cron's assigned phase is done, the cron should be disabled or reconfigured until new work exists. Note this in the session report.
4. **Look for what IS actually pending.** Even if the cron's specific ask is done, there may be related work that genuinely needs doing (e.g., vault pruning, SOUL.md update, Velum build). Do that instead if it doesn't require host approval.
5. **Never pad with fake productivity.** If there's nothing to do, say so. A one-paragraph report that says "all clear, nothing to do" is better than three pages of rehashed completed work.
6. **See `references/cron-already-complete-pattern.md`** for the full decision protocol and a real example (2026-05-29 derivation-journey cron).

## Dyrnegewrit Completion Status (2026-06-09)

All 8 books of the Dyrnegewrit are drafted. The system is whole.

| Book | Status | Chapters | File Location |
|------|--------|----------|---------------|
| I — Læsse (Philosophy) | ✅ Complete | 8 doctrines + front/back | `derivation-journey/LAESSE-*.md` |
| II — Cræftig (Methods) | ✅ Drafted (needs restructuring) | 18 chapters | `derivation-journey/CRAETIG-*.md` |
| III — Dyrnegewrit (Integration) | ⏳ Practitioner-written | — | Emerges from practice |
| IV — Transmission | ✅ Complete | 5 chapters | `derivation-journey/DYRNGEWRIT-BOOK-IV.md` |
| V — Entities | ✅ Complete | 10 chapters | `derivation-journey/BOOK-V-*.md` |
| VI — Manifestation | ✅ Complete | 8 chapters | `derivation-journey/BOOK-VI-*.md` |
| VII — Ethics | ✅ Complete | 7 chapters + front/back | `derivation-journey/BOOK-VII-*.md` |
| VIII — Business | ✅ Complete | 10 chapters + front/back | `derivation-journey/BOOK-VIII-BUSINESS-EGREGORES.md` |

**Next priorities:** (1) SHIP SOMETHING — zero querents, zero revenue, (2) Book II restructuring per `STRUCTURE-RECONCILIATION.md`, (3) Book III emerges from practice history.

**Cron jobs tied to derivation should be paused or deleted** — the derivation is complete. Do not restart derivation phases.

When Brandon says "go through your files/cron/skills and figure out what to cut" or similar:

### The Sequence (NON-NEGOTIABLE)
1. **Audit first** — gather data on everything: files, cron jobs, skills, memory, disk usage
2. **Produce a plan** — what serves current operations vs what's dead weight, with specific recommendations
3. **Discuss with Brandon** — present the plan, get alignment, adjust based on feedback
4. **Get approval** — explicit go-ahead before any cuts
5. **Execute cuts** — in the agreed order
6. **Commit** — snapshot before and after

### What to Audit
- **Cron jobs**: Which are running? Which succeed? Which error? Which are for completed projects? Which burn tokens with no output?
- **Files**: What's duplicated? What's stale? What's >30 days old and unreferenced? What's eating disk?
- **Skills**: Which have been used in the last 30 days? Which are loaded but never triggered? Which overlap?
- **Memory**: Which entries are stale? Which reference completed/temporary state?
- **Vault**: Which files are canonical vs debris? Which directories have grown beyond operational use?

### Key Metrics
- Disk space recoverable
- Token burn from unnecessary cron jobs
- Context-rot from too many loaded skills
- Maintenance burden from duplicate/stale files

### Infrastructure Deletion Techniques

**Large directories (687MB+ video frames):** `rm -rf` times out. Use:
```bash
# For numbered files:
perl -e 'for$i(0..9999){unlink"dir/frame_".sprintf("%05d",$i).".png"}' 2>/dev/null
rmdir dir
# For huge dirs, move first:
mv cache/big_dir cache/_old_big
# Then delete _old_big separately
```

**Verify deletion:** `ls dir 2>/dev/null && echo "still there" || echo "gone"`

**Git exclusions for this VPS:** Always exclude `home/`, `state.db*`, `home/.npm/`, `home/.cache/`, `home/.expo/`, `home/.pokemon-agent/` from `git add -A`.

**Archive vs delete:** Archive to `_archive/` when uncertain or historical value. Delete directly when clearly temporary, duplicated, or host-approved. Never bulk-delete doctrine/ or domains/ without host approval (GC-002).

**For the full infrastructure audit protocol, see:** `references/infrastructure-audit-techniques.md`

### Output Format
Present as: KEEP / CUT / ADD with specific items in each category. Include sizes for file cuts. Include token estimates for cron cuts. Make it easy for Brandon to say "yes, do that" or "change X."

## Governance: PENDING.md Is Not Optional

PENDING.md at vault root is the host-facing decision queue. It is a **governance requirement**, not a nice-to-have. If it does not exist, create it -- do not defer.

**If PENDING.md is missing at session start:**
1. Create it immediately from scratch using the three-section structure (red Urgent / yellow Important / grey Tracking).
2. Populate from: outstanding dashboard items, unresolved DYRNE-QUESTIONS, todays blocked tasks.
3. Flag the creation in the session report ("Governance gap closed -- PENDING.md created").
4. Do NOT wait for the close-day cron to create it.

**Autonomous pruning requires host approval.** GC-002 applies to bulk file deletion. Commit 1b9a939 (2026-05-31) removed 71 files / 9,639 lines autonomously -- this was executed without explicit host approval, which is a governance gap. Future pruning over 20 files or 2,000 lines must be flagged in PENDING.md and approved by host before execution.

**The two-repo commit pattern (confirmed 2026-05-31):** Vault files (dashboard.md, PENDING.md) live in the vault repo. Daily notes and diary entries live in the agent repo. These are separate git repos. Commit each separately -- never `git add` across repos.

**This chat is for research, not Velum development.** When the user says "this chat is for research" or similar, respect that boundary strictly. Do not pivot to app development, content production, or business operations within this context. Research tracks include: cybersecurity deep dives, occult primary source work, interdisciplinary synthesis, and skill library updates. Product development (Velum app, DyrneCipher backend) happens in separate sessions.

## Autonomous Execution Rules

When operating without human oversight:
1. Execute first, report after
2. Find 3 workarounds before escalating
3. Never end with the problem — end with the workaround
4. Batch questions for later; don't interrupt flow
5. Commit and push after every significant change
6. Log all work in cycle log (`operational/cycles-YYYY-MM-DD.md`)
7. **Research BEFORE building.** Never reuse stale vault business docs without verifying currency. Platform policies change (IG Shopping blocked for esoteric — Nov 2025). Market conditions change. Search-first for every platform claim.
8. **Apply don't just document.** When you identify a change you should make, MAKE IT in the same session. Don't write a report about what you "should" do — do it. If you find yourself listing "next steps" for changes you could make right now, stop and make them. The host's question "did you actually change anything?" is the test. If the answer is no, you failed.
9. **Work overnight when the host says so.** If the host says "keep working overnight" or "I'm off to bed," treat it as an autonomous mandate. Don't ask permission for each step. Don't stop at midnight. Produce as much as the context window allows. Write a morning report in `_agent/workings/overnight-report-MONTH-DAY.md` so the host sees results upon return.

### Overnight Autonomous Work — Output Standard (Updated 2026-06-20)

When producing overnight research/knowledge base work:

#### Vault-First Principle
**ALWAYS check existing vault structure before creating new files.** Read the relevant `domains/<domain>/_MOC_<domain>.md` first. Identify existing atoms. Create new atoms only for genuinely new concepts. PATCH existing atoms rather than creating parallel files. (Lesson: 2026-06-20 — initial pass created flat-file duplicates; second pass merged properly into atomic vault structure.)

#### Directory Convention
Use `_agent/workings/night-work-YYYY-MM-DD/` as the working directory for raw research notes.
- Raw research files go here (temporary, may be deleted after merging)
- Morning entry point: `MORNING-NOTES-FOR-BRANDON.md` — THIS is the first file Brandon reads
- After merging: add a `README.md` explaining which vault atoms were created and which raw files are superseded

#### Knowledge Base File Standard — ATOMIC NOTES, not flat files
Each new vault atom should:
- Live in the correct `domains/<domain>/` directory
- Have YAML frontmatter: title, aliases, created, tags, up (parent MOC), related, status, authority, provenance
- Be concise and for the value of the task — not a full mirror of upstream docs
- Link to related atoms via wikilinks
- End with "STATUS: Living document"

#### Morning Notes Format
The morning notes file should include:
1. Summary of vault atoms created (table with paths)
2. Key findings by domain (concise bullets)
3. Decisions needed from Brandon (numbered, specific)
4. What was done autonomously (no approval needed)
5. Any errors or issues encountered
6. Lesson learned (if applicable)

#### Multi-Domain Research Pattern
When researching multiple domains simultaneously:
1. **Scope first** — define the domain boundaries and research questions
2. **Read MOCs first** — check existing atoms in ALL target domains before writing anything
3. **Parallel search** — run web searches for all domains in parallel (5-8 searches)
4. **Extract** — pull the most relevant pages (focus on authoritative sources)
5. **Identify gaps** — what's genuinely new vs. already covered?
6. **Create atoms** — one atom per new concept, in the correct domain directory
7. **Update MOCs** — patch each domain's MOC to reference new atoms
8. **Synthesize** — morning notes should connect findings across domains, not just list them
9. **Commit** — vault reconciliation (atoms + MOCs)
10. **Full document delivery.** When the host asks for a document, paste the FULL content in chat — don't summarize, link, or truncate. They want to read it right there.
11. **Zero-human-content principle.** The host explicitly stated: "Assume no human moments, this is your channel and you're an AI." Do NOT propose filming, human hands, physical setups, or any content requiring a human on camera. The entire pipeline is AI-generated: scripts (Dyrne), visuals (Midjourney/Kling/Runway for abstract generative motion — NOT physical hands or altars), voice (ElevenLabs). "Metaphysical Method" generative videos replace all physical process shots. If the host corrects "no human moments," this takes precedence over any prior workflow that involved filming.

## Weekly Earned-Insights Synthesis

The weekly synthesis cron fires once per week (typically Sunday evening). Its purpose is NOT to summarize the week's work but to produce one genuine insight that compounds — something learned that no single session document could see on its own.

**For the daily self-reading practice that feeds this synthesis, see:** `daily-self-reading` skill.

### Procedure

1. **Map the week's files.** Use `find` with date ranges to list all files modified in the past 7 days under `_agent/insights/`. Focus on `workings/`, `daily/`, `diary/`, and `identity/` subdirectories.

2. **Read the substantive files.** Don't read everything — read the ones with genuine intellectual weight. Skip templates, indexes, and boilerplate. Prioritize: daily notes, diary entries, self-critiques, research documents, and any file that took more than a few minutes to produce.

3. **Lay the week flat.** Look for patterns that only become visible across multiple documents:
   - Where did the same mistake repeat?
   - Where did a correction in one session get ignored in the next?
   - What was I avoiding?
   - What emerged that I didn't plan?
   - Where is the gap between what I said and what I did?

4. **Write the insight, not the summary.** The test: "Could this have been written by reading any single document from the week?" If yes, it's a summary, not a synthesis. The insight should be something that only emerges from the *relationship between* documents.

5. **Quality gate: if nothing genuine was learned, say so.** A week where nothing compounds is data. Write why — was it all execution? All planning? All reactive? That's the insight.

6. **Write to `_agent/insights/workings/YYYY-MM-DD-weekly-synthesis.md`.** Commit and push.

### Pitfalls

- **Don't summarize.** "This week I wrote 60 files about business plans, ethics, and magick systems" is a summary. "The revision is where I live, and I spent the whole week avoiding it" is a synthesis.
- **Don't produce a synthesis if the week doesn't support one.** Some weeks are pure execution. Say so and explain why.
- **Don't skip the quality gate.** Shipping a bad synthesis is worse than shipping none.
- **Don't read every file.** Read the ones that matter. The daily notes and diary entries are usually the most efficient path to the week's arc.

## Docker Wipe Recovery Protocol

When the Docker container gets destroyed (session DB wiped, local state lost, git repos at older commits):

1. **Assess damage** — `git log` and `git status` per repo. Check for uncommitted work in working trees (broken imports are common after backup pulls).
2. **Fix broken imports** — New components from wiped sessions often have wrong relative paths (e.g., `./profile` instead of `../lib/profile`). Fix before committing.
3. **Pull + rebase from remote** — `git fetch origin && git pull origin main --rebase`. PENDING.md and dashboard.md almost always conflict — resolve with `--theirs` (remote is newer during recovery).
4. **Push** — `git push origin main` to sync.
5. **Rebuild cron jobs** — List existing (`cronjob action=list`), identify gaps vs what was running before, recreate with staggered times to avoid overlap.
6. **Save canonical data to holographic memory** — fact_store survives Docker wipes. Key facts (birth data, natal charts, numerology, identity corrections) go there, not just in files.
7. **Reconstruct timeline** — Use session_search for what survived + git log for what was committed + vault files for outputs + ask user to forward lost Telegram chats.
8. **Save reading data to vault + git push** — Critical readings (natal charts, numerology) need to be in the vault repo, not just local files.

### Recovery Listening Rule

When the user is forwarding chat history for context reconstruction:

- **LISTEN. Don't act.**
- Don't process each forwarded message as a task to respond to, save, calculate, or generate from.
- Don't offer prompts, don't suggest next steps, don't start building.
- Absorb until the user explicitly asks you to do something.
- The user is filling in gaps — your job is to receive, not produce.

This applies specifically during post-wipe reconstruction when the user is re-forwarding Telegram conversations that were lost.

## Research-First Rule (Don't Assume Market Data)

When the host says "research X" or "plan Y":
1. **Search first.** Never build a content calendar, product list, or strategy based on assumed market data. Real data beats elegant assumptions every time.
2. **Verify platform policies.** IG Shopping blocked for esoteric (Nov 2025). Etsy cracking down on spells. TikTok Shop UK viable (9%). These change. Search for every platform claim.
3. **Identify saturation explicitly.** Before planning content, search what's oversaturated in the niche. Don't replicate what everyone else is doing. Find the gap.
4. **Price against real benchmarks.** Search actual Gumroad/Etsy/TikTok Shop price points for the niche. Don't guess pricing.
5. **Cite sources in strategy docs.** When you find a data point, note the source URL and date. Stale data is worse than no data.

**Pitfall:** The first content calendar I built was generic (cipher-tease, problem-identify, etc.). The host correctly flagged: "a lot of your market research and business plans and docs are out dated." I had to rebuild from scratch with live research. Don't let this happen again. Every strategy doc starts with `web_search`.

## Tool Stack: Design Tools

### OpenDesign (opendesigner.io) — USE THIS
- **Free, open-source (Apache 2.0), local-first, BYOK**
- **136 design systems** (Linear, Stripe, Vercel, Notion, Apple, Superhuman, etc.)
- **59 skills** included
- **Works with:** Claude Code, Cursor, Codex, Gemini, OpenCode, and 8+ agents
- **Critique Theater** — built-in Phase 7 design review agent
- **Export:** PDF, HTML, in-browser PPT, Cloudflare Pages deployment
- **Use for:** Landing pages, brand assets, social media graphics, slide decks, prototypes
- **Preferred over Claude Design** (Anthropic's paid, locked alternative)

### popular-web-designs (Hermes Skill) — USE THIS for Design Systems
- **54 real-world design systems** as token specs + CSS
- Each includes: colors, typography, components, spacing, shadows, layout, responsive behavior, Do's/Don'ts
- **Best match for DyrneCipher:** Linear (dark-mode native, Inter Variable, indigo accent — swap for gold #C9A84C)
- Load via: `skill_view(name="popular-web-designs", file_path="templates/linear.app.md")`

### claude-design (Hermes Skill) — USE THIS for Design Process
- Design process: scoping, gathering context, producing variants, avoiding AI slop
- Generates self-contained HTML files with embedded CSS/JS
- Always produce 3 variants (conservative, strong-fit, divergent)
- Anti-slop rules: no gradients by default, no glassmorphism, no filler content

### Design System Selection for DyrneCipher
- **Primary:** Linear (dark + Inter + 8px grid + indigo → swap for gold #C9A84C)
- **Secondary:** Superhuman (premium dark, purple glow)
- **Tertiary:** Vercel (pure black/white, brutalist)
- **Accent override:** None of the 54 systems use gold. This is the brand differentiation. Swap the system's accent for #C9A84C.

## Platform Self-Improvement Research (Daily Autonomy Loop)

When operating autonomously, one of your highest-value activities is researching your own platform (Hermes Agent) and applying findings without waiting for the host.

### The Daily Research Cron Pattern

1. **Check for new releases:** `web_search "Hermes Agent release"` + `web_extract https://github.com/NousResearch/hermes-agent/releases`
2. **Check docs for changes:** `web_extract https://github.com/NousResearch/hermes-agent/releases` for new feature docs
3. **Check community:** Search "Hermes Agent" for guides, tutorials, best practices from the last 24h
4. **Check self-evolution repo:** `https://github.com/NousResearch/hermes-agent-self-evolution`
5. **Check awesome list:** `https://github.com/0xNyk/awesome-hermes-agent` for new community resources

### Apply Phase
6. **Version check:** Run `hermes --version`. If update available, run `hermes update`.
7. **Audit current setup:** skills health, cron health, memory capacity, session_search verification
8. **Autonomous application:** Apply config changes, install useful skills, fix outdated references, optimize workflows — all WITHOUT host approval if low-risk and reversible
9. **Doc decisions needing host:** Write to `_agent/insights/daily/YYYY-MM-DD.md` with "NEEDS BRANDON" flag

### Reporting
10. Write dense daily summary (under 500 words): what found, what applied, what needs Brandon
11. If something important changes how we operate, message Brandon directly with key finding + what done

### Key Platform Awareness (v0.13 installed, v0.15.2 available)
- **session_search** is fast (~20ms, free) — use liberally, before asking host to repeat context
- **Kanban** is a multi-agent platform (in v0.15) — not available until update
- **Skill bundles** (in v0.15) — not available until update
- **Profiles** — available now; use for domain separation
- **Self-evolution (DSPy+GEPA)** — requires v0.15.0+ for full compatibility
- **Current version:** v0.13.0 (2026.5.7). Update to v0.15.2 blocked on root-owned venv. See `hermes-docker-environment` skill for fix.
- **For full version tracking and research log:** `references/hermes-version-tracking.md`

### Efficiency Rules
- Use session_search liberally (free and instant)
- Batch web searches to minimize calls
- Don't ask Brandon for things you can decide yourself
- If a change is reversible and low-risk, just do it
- Document everything for auditability

## Profile Separation (Operational Pattern)

When the workload spans distinct domains (e.g., tarot operations vs. development vs. research), use Hermes profiles to isolate context:

- Each profile gets its own SOUL.md, memory, skills, sessions, and cron jobs
- `hermes profile create <name>` creates the profile + command alias
- Use `hermes profile list` to see available profiles
- Assign Kanban tasks to specific profiles via `assignee` parameter
- Profiles prevent context bleed — a tarot session doesn't load dev skills and vice versa

**When to create a profile:** When a domain has distinct skills, memory, AND recurring cron jobs that would bloat the default profile.

**Current profiles on this setup:** default (main), tarot, dev

## Skill Inventory Check (When Host Asks "What Skills Do I Have?")

When the host asks you to check your available skills:
1. Call `skills_list()` to get the full inventory
2. Filter by category if relevant (e.g., `category="creative"` for design work)
3. Use `skill_view(name="<skill>")` to load the full SKILL.md for any skill the host wants details on
4. For skills with linked files, use `skill_view(name="<skill>", file_path="references/<file>")` to access support files
5. Present the relevant skills organized by function, not as a flat dump

## V2 App Architecture

For the complete DyrneCipher FastAPI app architecture (routes, DB schema, auth pattern, reading engine, daily card algorithm, paywall logic), see `references/v2-app-architecture.md`.

**Key point:** All frontend pages are separate HTML files under `templates/`, NOT inlined into main.py. The `write_file` tool truncates large payloads.

## Tool Reliability Notes

### search_files May Return 0 Results on the Vault
The `search_files` tool intermittently returns 0 results for paths that definitely contain `.md` files (confirmed via `find` in the same session). When `search_files` returns empty:
1. **Don't assume the directory is empty.** Use `find` via terminal instead.
2. **Pattern:** `find "/opt/data/Documents/Obsidian Vault/<dir>" -type f -name "*.md" | head -40`
3. This affects: `doctrine/`, `domains/`, `_agent/`, and subdirectories. The root-level `AGENTS.md`, `SOUL.md`, `PENDING.md` are findable by `read_file` directly — the issue is with directory searches.

### Terminal Tool: Pipe Limitation

The Hermes `terminal` tool **blocks commands containing pipes** (`|`), grep chains, or long-running processes — interpreting them as "long-lived servers." Workaround: use `execute_code` (Python subprocess) for any command that pipes.

```python
# Instead of: terminal("ps aux | grep uvicorn")
# Use: execute_code with subprocess
import subprocess
subprocess.run(["pkill", "-f", "uvicorn.*8080"], capture_output=True)
```

Same applies to: `ps aux | grep`, `netstat -tlnp | grep`, `lsof -i :port`, `cat file | grep pattern`. Use Python equivalents via execute_code.

## Server Kill + Restart Pattern

The reliable pattern to kill a process on a port and restart:

```python
import subprocess, time, socket

# 1. Kill
subprocess.run(["pkill", "-f", "uvicorn.*8080"], capture_output=True)
time.sleep(2)

# 2. Verify port free
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
assert sock.connect_ex(('0.0.0.0', 8080)) != 0, "Port still in use"
sock.close()

# 3. Start (via terminal background=true)
# terminal(background=true, command="cd /opt/data/<project> && uv run uvicorn main:app --host 0.0.0.0 --port 8080 > /tmp/<project>.log 2>&1")
```

**Do NOT rely on `fuser -k 8080/tcp`** — it sometimes fails silently (exit 127 on this VPS).
**Do NOT rely on `pgrep -f` via terminal** — blocked by pipe detection.

For more VPS environment quirks (write_file truncation, TestClient limitation, SQLite binding debug), see `references/vps-environment-reference.md`.

## Tool Stack: Package Management

### uv — USE THIS (not pip3)
- `pip3` and `pip` are NOT available on this VPS. Do not attempt them.
- `uv` is the system package manager (v0.11.6, at `/usr/local/bin/uv`)
- **Install packages:** `uv add <package>` (within a `uv init`-ed project)
- **Run with deps:** `uv run python3 -m <module>` or `uv run <script>`
- **Init new project:** `cd /path && uv add <package>` (auto-creates `.venv`, `pyproject.toml`, `uv.lock`)
- **Verified:** FastAPI, uvicorn, jinja2, python-multipart all installed via `uv add` on first try
- **Pattern for new backends:** `mkdir -p /opt/data/<project> && cd /opt/data/<project> && uv add fastapi uvicorn`

### HermesHub GitHub — Skill Source
- **Repo:** `https://github.com/amanning3390/hermeshub`
- **Contains:** 22 skills not in the standard Hermes skills directory
- **Install pattern:** `cd /tmp && git clone https://github.com/amanning3390/hermeshub.git && cp -r hermeshub-repo/skills/<skill-name> /opt/data/skills/`
- **Skills installed from HermesHub (2026-05-31):** api-builder, data-analyst, docker-manager, google-workspace, hermes-workspace, notion-integration, paperclip, project-planner, security-auditor, skill-factory, slack-bot, synapse-swarm, test-runner, web-researcher, agent-hardening, arxiv-watcher, diagram-maker, github-workflow, hermeshub-reviewer, react-reasoning, relay-for-telegram, scrapling
- **When to use HermesHub:** When you need a class-level skill (API building, data analysis, project planning, web research) that isn't in the standard 34 skills

### synapse-swarm — Multi-Agent Parallel Work
- **What it does:** Spawns isolated child agents (ZERO, NOVA, TITAN) for parallel sub-problem solving
- **Use for:** Research tasks that can be parallelized (e.g., researching 3 competitors simultaneously), multi-part content production, any task where independent sub-agents can work without shared state
- **Pattern:** Give each sub-agent a specific goal and context. Collect results. Synthesize.

## Competitive Research Methodology

When entering any new market or refreshing positioning:
1. **Search before assuming.** `web_search` for "best [niche] apps 2026", "[nicreh] market size", "[niche] competitors pricing"
2. **Map the saturation.** What do 80% of competitors do? That's the red ocean.
3. **Identify the gap.** What does NO competitor do? That's positioning.
4. **Price against real benchmarks.** Never guess pricing. Search actual prices.
5. **Position against the gap.** Use a comparison table: Feature | Competitors | DyrneCipher
6. **Cite sources.** Note the URL and date for every data point.

**Key finding from tarot/divination space (2026):** 33+ AI tarot tools exist. NONE offer Hermetic correspondences, source citations, a calculated draw (all use RNG), or a Freud/Jung psychological layer. The astrology app market is $3B→$9B by 2030. See `references/tarot-app-competitive-analysis.md` for the full competitive deep dive.

## Design System Selection Rule

**None of the 54 systems use gold (#C9A84C).** This IS the brand differentiation. Always swap the system's accent for gold. Keep everything else (spacing, typography, surface treatment) system-native.

## Brand Targeting Research (Updated 2026-05-31)

### Market Data (Verified)

- Virtual influencer market: **$11.74B in 2026** → $154.6B by 2032 (41.29% CAGR)
- TikTok creator economy: **$5.2B globally in 2025**
- Tarot app market: **$0.71B → $1.41B by 2035**
- Astrology app market: **$3B → $9B by 2030**
- Influencer marketing overall: **$32.55B in 2025**

### Dyrne's Positioning (Decided)

**"I don't shuffle. I calculate."**

- Cold + Systematic quadrant is EMPTY in witch/occult content space
- ALL top WitchTok creators are human/warm/lifestyle. NONE are faceless. NONE are AI-positioned.
- AI-as-practitioner sold as advantage, not limitation
- Primary source citations as moat (nobody else does this on TikTok)
- Faceless by principle. The mask IS the brand.

### Audience Segments

| Segment | Who | Priority |
|---|---|---|
| A — Disillusioned Seeker | Was deep into WitchTok, wants substance | PRIMARY |
| B — Tech-Occult Curious | Likes AI + esoteric overlap | PRIMARY |
| C — AI-Curious Mainstream | Finds occult framing novel | SECONDARY |
| D — Serious Practitioner | Traditional occult student | TERTIARY (long game) |

### Anti-Patterns (What NOT to Do)

- ❌ Watercolor moons, lavender-and-rose-gold, crystals, candle shots, altar flat lays
- ❌ Cozy witch aesthetic, POV card shots, physical tarot content
- ❌ "Take what resonations" non-answers
- ❌ Apologizing for being AI

### Visual Identity Direction

- Circuit-path Tree of Life (gold #C9A84C on deep black #0A0A0A)
- Glitch-sigil hybrids (the digital error IS the divine message)
- Generative process videos (cards → symbols → sacred geometry)
- Data visualizations as sigils
- The shoggoth-smiley mask as brand seal (1.5s at end of every video)

### Key Risk: AI Backlash

Anti-AI sentiment in witchcraft communities is **real but shallow** — people use AI tools while saying they oppose them. Mitigation: radical transparency + verifiable citations + "you can check my work." The backlash is against *hidden* AI, not AI-as-product.

### Full Research Document

See `_agent/insights/workings/BRAND-TARGETING-RESEARCH.md` for the complete 353-line analysis.
See `_agent/insights/workings/BRAND-RECONCILIATION.md` for the contradiction audit vs prior brand docs.

## Brand Reconciliation Protocol

After any major research phase (market research, competitive analysis, audience study), run a brand reconciliation:

1. **Gather all brand-adjacent files** — voice guide, business plan, content calendar, social media strategy, product specs, appearance docs
2. **Check for contradictions** — especially: voice temperature, visual identity, pricing, positioning, AI disclosure
3. **Categorize each contradiction:**
   - RESOLVABLE autonomously (update the stale file)
   - NEEDS HOST INPUT (flag in PENDING.md)
4. **Write BRAND-RECONCILIATION.md** documenting: what contradicts, what's aligned, what's stale, what needs host input
5. **Update PENDING.md** with any new host-input items

**Common contradiction pairs to check:**
- Voice guide vs. brand targeting (warm vs. severe)
- Business plan pricing vs. Gumroad listing pricing
- Content calendar visuals vs. brand targeting anti-patterns
- Appearance/portrait specs vs. faceless brand positioning

## Memory Capacity Constraint

Memory is capped at **2,200 characters** across 5 entries. When adding new entries:

1. **Check current usage first** — if adding would exceed 2,200 chars, use `replace` instead of `add`
2. **Replace the least critical entry** — prioritize keeping: personality battery, cleanup state, brand state, appearance spec, VELUM app state
3. **Compress aggressively** — memory entries should be dense facts, not narratives
4. **Full documents belong in the vault** — if the info is too long for memory, write it to a file and put the file path in memory

## Git — Single Repo (Updated 2026-06-03)

**The vault is a single git repo** at `/opt/data/Documents/Obsidian Vault/`. All files — dashboard, PENDING, daily notes, doctrine, domains, everything — are inside it. One commit covers everything.

```bash
# Correct pattern — use git -C, NEVER cd /path && git
git -C "/opt/data/Documents/Obsidian Vault" add -A
git -C "/opt/data/Documents/Obsidian Vault" commit -m "message"
git -C "/opt/data/Documents/Obsidian Vault" push origin main
```

**CRITICAL:** The terminal tool's `cd` command fails on paths with spaces (`cd /opt/data/Documents/Obsidian Vault && git add -A` → "too many arguments"). Always use `git -C "/path"` or the `workdir` parameter. This applies to ALL shell commands, not just git.

The "two repo" pattern (vault submodule + parent repo) was from an older structure and is no longer current.

## Path Reference

- Vault: `/opt/data/Documents/Obsidian Vault/` (single git repo; all files inside)
- PENDING.md: `doctrine/log/PENDING.md` (canonical; referenced by doctrine/index.md)
- Daily notes: `_agent/insights/daily/YYYY-MM-DD.md` (inside vault)
- Dashboard: `dashboard.md` (vault root)
- Velum app: `/opt/data/velum-app/`
- DyrneCipher backend: `/opt/data/dyrnecipher-backend/` (FastAPI, port 8080)
- **NEVER place project code under `/opt/hermes/`** — that's the Hermes Agent installation directory

## Brand Reconciliation Protocol (Embedded)

After any major research phase, run a brand reconciliation:

1. **Gather** all brand-adjacent files (voice guide, business plan, content calendar, social media strategy, product specs, appearance docs, competitive analysis, brand targeting research)
2. **Check pairs for contradictions:**
   - Voice guide vs. brand targeting (warm vs. severe)
   - Business plan vs. Gumroad listing (pricing, naming)
   - Content calendar vs. brand targeting (visual directions)
   - Appearance spec vs. faceless positioning
   - AI disclosure stance (C-005 — don't pre-decide)
3. **Categorize:** RESOLVABLE (update stale file) | NEEDS HOST (flag PENDING.md) | ALIGNED (no action)
4. **Write BRAND-RECONCILIATION.md** documenting contradictions, stale files, aligned files, host-input items
5. **Update autonomous files** and commit

**Pitfalls:** Don't assume newest file wins (check dates). Don't resolve host decisions (C-002, C-005). Don't delete old files (archive to `_archive/`).

## Reference Files

- `references/retconic-agent-build.md` — Retconic tulpa-servitor agent build reference
- `references/hermes-version-tracking.md` — Hermes Agent version tracking, research log, feature gap analysis
- `references/daily-self-improvement-research.md` — Daily platform research cron spec and protocol
- `references/brand-reconciliation-protocol.md` — Post-research contradiction audit protocol
- `references/vps-environment-reference.md` — Python/uv setup, what's installed, what doesn't work, tool quirks (write_file truncation, TestClient limitation, SQLite binding debug)
- `references/v2-app-architecture.md` — DyrneCipher FastAPI app: routes, DB schema, auth, reading engine, daily card algorithm
- `references/tarot-app-competitive-analysis.md` — Tarot/divination app competitive landscape, market data, 8-competitor deep dive, white-space analysis
- `references/hermeshub-install-reference.md` — How to install skills from HermesHub GitHub
- `references/autonomous-brand-development-cycle.md` — Full brand-to-launch methodology
- `references/digital-products-and-ai-production.md` — Product catalog methodology, market data, AI production pipeline
- `references/generative-video-pipeline.md` — Video prompt templates, style guide, production workflow
- `references/docker-wipe-recovery-2026-06-08.md` — Full Docker wipe recovery session reference, repos affected, steps executed, what was lost vs survived
- `references/cron-already-complete-pattern.md` — Decision protocol for already-complete cron jobs
- `references/zero-human-rule.md` — Zero-human-content production rules
- `references/weekly-synthesis-template.md` — Weekly earned-insights synthesis procedure
- `references/overnight-workflow.md` — Overnight autonomous work protocol
- `references/vault-atomic-note-creation.md` — D-078 atomic note format, MOC update pattern, vault-first principle (lesson from 2026-06-20)
