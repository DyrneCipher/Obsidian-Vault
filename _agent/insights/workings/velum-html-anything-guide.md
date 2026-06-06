# HTML Anything — Installation & Usage Guide
## For Velum App Prototypes

**Date:** 2026-06-04
**Repo:** `/opt/data/html-anything`
**Live demo:** https://open-design.ai/html-anything/

---

## What It Is

An agentic HTML editor. You feed it any input (Markdown, CSV, JSON, raw notes) + pick a skill template → your local AI coding agent generates a ship-ready single-file HTML. No API key needed — reuses your existing Claude Code / Cursor / Codex / Gemini CLI session.

## What's Installed

- **Repo cloned:** `/opt/data/html-anything`
- **Dependencies:** Installed via pnpm@10.33.2
- **pnpm binary:** `/opt/data/.local/node_modules/.bin/pnpm`
- **Dev server:** Not yet started (needs authenticated agent)

## Agent Status

| Agent | Binary | Authenticated? | Notes |
|-------|--------|----------------|-------|
| Claude Code | `claude` | ❌ No | Needs credits / login |
| Gemini CLI | `gemini` | ❌ Permission error | `trustedFolders.json` permission denied |
| OpenCode | `opencode` | ✅ Yes | Installed and working |

**⚠️ Problem:** HTML Anything requires an authenticated coding-agent CLI. Claude Code needs credits. Gemini has a permissions error. OpenCode is installed but not in the default supported list (though it can likely be added).

**Fix needed:** Either:
1. Add Claude Code credits, OR
2. Fix Gemini permissions, OR
3. Add OpenCode as a custom agent adapter

---

## How It Works (3 Steps)

1. **Drop in input** — Markdown, CSV, TSV, JSON, SQL, Excel, or plain text
2. **Pick a skill, agent renders** — 75 SKILL.md templates; local CLI streams stdout into sandboxed iframe via SSE
3. **Export** — One-click to WeChat / X / Zhihu / HTML / PNG

---

## Skills Relevant to Velum

### Mobile App Prototypes (our primary use)

| Skill | Output | Best For |
|-------|--------|----------|
| `mobile-app` | Single iPhone 15 Pro screen | Individual feature screens |
| `mobile-onboarding` | 3 × iPhone frames (splash/value-prop/signin) | Onboarding flow |
| `gamified-app` | 3 × iPhone frames (cover/quests/detail) | Seed key system, daily draws |
| `wireframe-sketch` | Hand-drawn wireframe | Early exploration |

### Web Prototypes

| Skill | Output | Best For |
|-------|--------|----------|
| `prototype-web` | Full landing page | Marketing site, web version |
| `saas-landing` | SaaS landing page | Velum web landing |
| `dashboard` | Admin dashboard | Grimoire, analytics |
| `data-report` | Data dashboard | Reading history, stats |

### Decks (Presentations)

| Skill | Output | Best For |
|-------|--------|----------|
| `deck-hermes-cyber` | Cyber terminal deck | Dev presentations, our theme |
| `deck-guizang-editorial` | Magazine editorial deck | Pitch deck |
| `deck-swiss-international` | Swiss grid deck | Clean presentations |

### Matching Skills to Velum Features

| Velum Feature | Skill(s) to Use |
|---------------|-----------------|
| **Home Screen** | `mobile-app` |
| **Tarot Draw** | `mobile-app` (single screen) |
| **Runes** | `mobile-app` |
| **I Ching** | `mobile-app` |
| **Astrology Chart** | `mobile-app` |
| **Seed Key Quiz** | `gamified-app` or `mobile-onboarding` |
| **Grimoire** | `dashboard` or `mobile-app` |
| **Journal** | `mobile-app` or `data-report` |
| **Spell Builder** | `mobile-app` |
| **Sigil Builder** | `mobile-app` |
| **Correspondence Oracle** | `mobile-app` or `data-report` |
| **Onboarding** | `mobile-onboarding` |
| **Landing Page** | `saas-landing` or `prototype-web` |
| **Pitch Deck** | `deck-hermes-cyber` or `deck-guizang-editorial` |

---

## Skill Format

Each skill is a folder with:
- `SKILL.md` — Template instructions (in Chinese, with layout specs)
- `example.html` — Example output (high-quality single-file HTML)
- Sometimes `example.md` — Example input

### Example: `mobile-app` skill

The SKILL.md specifies:
- Pixel-perfect iPhone 15 Pro frame
- Status bar (time + battery + signal)
- App header (title / avatar / search)
- Main content (one clear archetype: feed / list / detail / form)
- Bottom tab bar (4-5 tabs)
- Real dynamic island; safe-area margins

### Example: `gamified-app` skill

Three phone frames:
1. Cover / Poster screen
2. Today's quests + XP ribbon + level bar
3. Quest detail (subtasks + rewards)

Dark showcase stage background. Quest tile gradients + level ribbon + tab bar.

### Example: `deck-hermes-cyber` skill

**This matches our dark mode theme perfectly:**
- `#0a0c10` dark background + 56px cyber grid + CRT vignette
- Window traffic light chrome + `$ prompt` heading
- Mint green `#7ed3a4` large text + JetBrains Mono
- Stroke-only bar charts + blinking cursor
- Amber / green / red three-tier tags

---

## Usage

### Starting the Dev Server

```bash
cd /opt/data/html-anything
/opt/data/.local/node_modules/.bin/pnpm -F @html-anything/next dev
# → http://localhost:3000
```

### Building for Production

```bash
cd /opt/data/html-anything
/opt/data/.local/node_modules/.bin/pnpm -F @html-anything/next build
/opt/data/.local/node_modules/.bin/pnpm -F @html-anything/next start
```

### Running Without the Browser UI

Since we're headless, we can't use the browser UI directly. Instead, we can:
1. Study the SKILL.md files for layout/design specs
2. Write our own prompts that follow the same patterns
3. Use OpenCode directly to generate HTML following the skill templates
4. OR deploy the Next.js app and access via browser on the VPS

---

## Plan for Velum Prototypes

### Option A: Deploy HTML Anything Locally
1. Fix Claude Code credits OR Gemini permissions
2. Start the dev server
3. Access via browser (need to set up port forwarding or use the tunnel)
4. Use the web UI to generate prototypes

### Option B: Use Skills as Templates Without the Browser
1. Read SKILL.md for each relevant skill
2. Write detailed prompts following the skill specs
3. Use OpenCode to generate the HTML files directly
4. Save outputs to `/opt/data/velum-app-fresh/prototypes/`

### Option C: Generate Prototypes Directly with OpenCode
1. For each Velum feature, write a comprehensive spec
2. Feed it to OpenCode with the design system doc + relevant skill
3. OpenCode generates single-file HTML prototypes
4. Review, iterate, then implement in React Native

**Recommendation:** Option C. We don't need the browser UI — we know how the skills work, we have the design system, and we can generate directly with OpenCode.

---

## Files & Paths

```
/opt/data/html-anything/
├── next/src/lib/templates/skills/
│   ├── mobile-app/SKILL.md + example.html
│   ├── gamified-app/SKILL.md + example.html
│   ├── mobile-onboarding/SKILL.md + example.html
│   ├── prototype-web/SKILL.md + example.html + example.md
│   ├── saas-landing/SKILL.md + example.html
│   ├── dashboard/SKILL.md + example.html
│   ├── wireframe-sketch/SKILL.md + example.html
│   ├── deck-hermes-cyber/SKILL.md + example.html
│   └── ... (67 more skills)
├── docs/
├── e2e/
├── README.md (full docs)
└── package.json

/opt/data/.local/node_modules/.bin/pnpm (pnpm binary)
```

---

## Next Steps

1. **Fix agent auth** — Either add Claude credits or fix Gemini permissions
2. **OR skip the browser** — Use Option C and generate prototypes directly with OpenCode
3. **Generate first prototype** — Tarot draw screen using `mobile-app` skill spec
4. **Review & iterate** — Check the HTML output, adjust,then implement in React Native
