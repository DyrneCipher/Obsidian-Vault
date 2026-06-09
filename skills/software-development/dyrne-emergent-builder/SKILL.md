---
name: dyrne-emergent-builder
description: "Use when rebuilding or extending Dyrne Terminal with Emergent-style app-builder discipline: source-of-truth docs, frontend-first vertical slices, explicit contracts, mobile-first QA, browser/console verification, and factual reporting."
version: 1.0.0
author: Dyrne
license: Proprietary
metadata:
  hermes:
    tags: [dyrne, app-builder, emergent-style, mobile-first, qa]
    related_skills: [velum-app, expo-react-native-development, subagent-driven-development, systematic-debugging]
---

# Dyrne Emergent Builder

## Overview

This skill governs high-quality Dyrne Terminal builds. It was derived from the Emergent system prompt repository and Brandon's correction: stop asking, stop performing, build independently, verify before reporting.

The goal is not to imitate Emergent's exact stack. The goal is to adopt the useful discipline: fast aha moment, strict verification, separate mock/contracts layer, mobile-first interaction, and no claims without evidence.

## When to Use

Use when:
- Building or rebuilding Dyrne Terminal / Velum.
- User asks for Emergent-quality output.
- App has drifted into broken state and needs a clean vertical slice.
- Turning a product feature document into implementation.
- Working overnight or autonomously without user clarification.

## Prime Rules

1. **No fake fixes.** Do not say fixed unless build/load/flow has been verified.
2. **Autonomy under standing directive.** If Brandon says he is going to bed, says "stop asking," or gives an overnight build goal, proceed independently from source-of-truth docs and first principles. Ask only for true blockers like missing credentials; otherwise build local/mock fallbacks and leave notes.
3. **Research before code.** Before implementing any feature, research how top apps in that category solve it. Study at least 3 competing apps. Identify what to match and what to beat. Write findings to `/opt/data/dyrne-rebuild-night/research-and-plan.md` before touching code.
4. **Licensing check isобязательный.** Dyrne Terminal is a commercial app. Before installing any npm package, check its license. AGPL, GPL, and SSPL packages must NOT be added without explicit approval. Preference order: MIT > Apache-2.0 > BSD > ISC > LGPL > anything-else-ask. When in doubt, build it yourself in pure TypeScript.
5. **Frontend-first vertical slice.** Build one polished flow before building every feature.
6. **Mock intentionally.** Put mock data and local AI fallback in explicit files. Do not scatter mock responses through UI.
7. **Contracts before backend.** If backend or LLM integration is needed, write `contracts.md` describing local mocks, API shape, and migration path.
8. **Mobile-first beats aesthetic.** Thumb targets, clear forms, no hidden dropdowns, no keyboard-obscured inputs.
9. **Warmth is required.** Dyrne is direct and precise, but not cold. Care beneath the cipher.
10. **Commit early.** After every working feature: `git add -A && git commit -m ...`.
11. **Verify with browser.** Use browser/screenshot/console checks whenever possible.
12. **Kill zombie infra before deploy.** Diagnose stale servers/tunnels before touching app code.
13. **Report factually.** State what was changed, what was verified, and what remains.
14. **Debugging voice is not theatre.** When the user reports breakage, drop elaborate occult/servitor narration. Be warm, brief, factual, and operational.
15. **Stop asking "should I proceed?"** When Brandon says "go to bed" or "you handle it," he means: execute, don't ask permission. Leave a morning report instead.

## Build Loop

For each slice:

1. **Spec extract**
   - Read the source-of-truth document.
   - Identify the user value in plain English.
   - Choose the smallest shippable flow.

2. **Plan**
   - Files to create/change.
   - Data model.
   - User flow.
   - Verification gates.

3. **Implement frontend with mock/local data**
   - No backend dependency for first aha moment.
   - Use localStorage/AsyncStorage for persistence.
   - Build interactable UI, not static mockups.

4. **Verify**
   - Install/build succeeds.
   - App loads in browser/mobile viewport.
   - Console has no fatal errors.
   - Main flow works manually.
   - Screenshot/vision review for layout.

5. **Commit**
   - Commit after verified slice.
   - Leave notes if anything is incomplete.

## Dyrne Terminal MVP Slice Order

1. **Handshake/Profile**
   - Name, birth date, birth time optional, location optional.
   - No fragile native date/time picker for web. Use mobile-friendly segmented pickers or simple dropdown controls.
   - Generate local profile and seed key.

2. **Chat Home**
   - Dyrne is home.
   - Local warm Dyrne voice engine.
   - Tool cards and quick replies.
   - AI provider settings can be added, but local fallback must work.

3. **Tarot Draw + Journal**
   - CSPRNG draw using Web Crypto.
   - One-card and three-card spread.
   - Meaning first, terminology second.
   - Save to journal.

4. **Numerology Dashboard**
   - Life Path, Expression, Soul Urge, Personality, Personal Year/Month/Day.

5. **Timing Strip**
   - Planetary hour / moon phase placeholders if exact location missing.

6. **Better AI Contract**
   - Provider abstraction for OpenRouter/direct providers.
   - Preferred reasoning model options: Gemini 2.5 Pro for large-context multimodal synthesis; Claude Sonnet 4.x for warm precise voice and coding; GPT-5-class for strong reasoning if available.
   - Never block app on missing key.

## Verification Gates

- [ ] Package install succeeds.
- [ ] Type/build succeeds.
- [ ] HTTP server returns 200.
- [ ] Browser loads root route.
- [ ] Console has no fatal errors.
- [ ] Mobile viewport onboarding works.
- [ ] Chat accepts input and responds.
- [ ] Tarot draw reveals cards and saves journal.
- [ ] Reload preserves profile/journal.
- [ ] Git commit created.

## Common Pitfalls

1. **Building too much before first verification.** Stop after a vertical slice and test.
2. **Native-only inputs on web.** Avoid `@react-native-community/datetimepicker` in web builds. Use `<select>` dropdowns instead.
3. **Tunnels mistaken for app bugs.** Check processes and local HTTP first.
4. **Aesthetic over usability.** Operative OS style must not obscure fields or buttons.
5. **Cold voice.** Terminal syntax is allowed; emotional absence is not.
6. **Direct SDK lock-in.** Use a provider abstraction so the final app can route to better models later.
7. **Uncommitted work.** Commit or it does not exist.
8. **AGPL dependencies in commercial apps.** Always check license before `npm install`. Swiss Ephemeris and its wrappers are AGPL. Build pure-TS alternatives instead.
9. **Research before code.** User explicitly requires studying 3+ competing apps before implementing any feature category. Don't skip this.
10. **Asking instead of doing.** When Brandon says "go to bed" or "you handle it," do NOT ask follow-up questions. Execute, leave a morning report.
11. **Flat UX — no sense of depth or transition.** Every screen must NOT feel the same. Card draw must feel like a ritual, not a form submission. Use CSS animations, 3D card flips, staggered reveals, and visual depth (shadows, glow, layered surfaces) to distinguish "browsing" from "doing." The bottom nav should feel like a command bar, not a menu.
12. **Handshake must have location dropdown AND sequential reveal.** Location field must show search results as a dropdown. Form fields should appear sequentially (not all at once) to avoid overwhelming the user. This is the first impression — it must feel like booting a terminal, not filling a form.
13. **Working in the wrong directory.** Always work in `/opt/data/dyrne-terminal-clean/`. Do NOT create new project directories. The private repo is `DyrneCipher/dyrne-terminal-v2` on the `master` branch. Push to origin after every commit.

19. **Three-repo confusion — know which is which.** There are three repos that look similar but serve different purposes. ALWAYS run `git -C <dir> remote -v && ls <dir>/src` to confirm before writing code:
   - `/opt/data/dyrne-terminal-clean/` — **The app.** Vite + React (not Expo). This is the Dyrne Terminal / Cipher Tarot product. Push to `DyrneCipher/dyrne-terminal-v2`.
   - `/opt/data/velum-app-fresh/` — **Old Expo app.** Legacy. May still run but is not the active build target. Do not start new work here unless explicitly asked.
   - `/opt/data/Documents/Obsidian Vault/` (synced to `/opt/data/Dyrne-Substrate/`) — **The vault.** Dyrne's memory, doctrine, domains, skills. Not the app. Never write app code here.
   The failure mode: editing App.tsx in velum-app-fresh when the live app is in dyrne-terminal-clean, or worse — writing code into the vault directory. Check first. Every time.
14. **False TS build errors from node_modules.** When `tsconfig.json` has `noEmit: true`, tsc errors from `node_modules/@types/react` (Iterable, ReactNode circular) are false positives. Run `npm run build` to verify — if vite builds successfully, ignore tsc-only errors from node_modules.
15. **write_file double-escapes braces.** The `write_file` tool double-escapes `{}` in JSX/TSX. For large file rewrites, use `terminal` with heredoc or `patch` mode instead. For CSS and pure data files, `write_file` is fine.
16. **Bundle size budget: 300KB main chunk.** Pure CSS animations only — no animation libraries. Exception: React Flow (`@xyflow/react`) is approved for SpreadDesigner but MUST be lazy-loaded via `React.lazy()` to keep the main bundle under 300KB. Always check `npm run build` output after adding deps.
17. **Surgical patches compound into mess.** When a file accumulates >3 patches touching overlapping regions, stop and rewrite it cleanly. One clean handoff beats five fragments. Always `read_file` the full file before deciding patch vs. rewrite.
18. **SpreadGraph is the tarot engine.** All tarot spreads are SpreadGraph objects (nodes + edges). The designer creates them, `lib/spread-engine.ts` compiles and executes them, ReadingTable renders them. Simple linear spreads are just SpreadGraphs with only sequential edges. User-created spreads save to `localStorage['dyrne.user_spread_graphs']`.

## References

- `references/competitive-research.md` — Feature-by-feature benchmarking against Labyrinthos, SelfGazer, Golden Thread, Co-Star, TimePassages, and other competitors. Updated after each research phase.
- `references/technical-patterns.md` — Project structure, deployment, license-safe deps, known quirks, natal chart engine details, correspondence system spec. Updated when stack or tooling changes.
- `references/swiss-ephemeris-licensing.md` — Why Swiss Ephemeris is AGPL and what pure-TS alternatives exist.

Use this concise format:

- Built: [actual changes]
- Verified: [commands/browser checks]
- Commit: [hash or pending]
- Remaining: [specific next work]

Never say "done" for unverified work.
