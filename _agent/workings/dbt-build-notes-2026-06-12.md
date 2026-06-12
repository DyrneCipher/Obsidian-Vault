# Dyrne Built Terminal — Build Session 2026-06-12

## Codebase Audit Results

### Already Well-Implemented (verified, no changes needed)
1. **SPREAD BUILDER** — Full aspect connection system with visual canvas lines, color-coded by type (sequence/tension/harmony/fusion), drag-to-reorder, add/remove connections
2. **PROFILE QUIZ** — "Other" mode with 9 simplified questions vs 16 for self, relationship context field, creates/updates profiles via `handleKeyGenerated`
3. **Numerology** — Uses `mainProfile.birthDate`/`fullName` preferentially, falls back to `seedKey`
4. **Onboarding** — 3 open questions (whatBroughtYou, cardThatStuck, whatDoYouWant) in ProfileForm, stored as `onboardingAnswers`
5. **Reading Pipeline** — Two-pass system in ReadingOutput.jsx (Pass 1: operational note, Pass 2: transmission at seeker level)

### Changes Made

#### 1. Responsive Tools Grid (Home.jsx + index.css)
- **Problem**: Inline `gridTemplateColumns: 'repeat(4, 1fr)'` on tools grid overrode CSS media queries
- **Fix**: Removed inline grid-template-columns, added `.tools-grid` CSS class with `grid-template-columns: repeat(4, 1fr)` as default, with `@media (max-width: 480px) → repeat(3, 1fr)` and `@media (max-width: 380px) → repeat(2, 1fr)`
- All 12 tools now display properly on all screen sizes (4 cols → 3 cols → 2 cols)

#### 2. ArcaneKey CSS Polish (ArcaneKey.jsx)
- **Problem**: Embedded `<style>` block had inconsistent border-radius and missing focus shadows vs app design system
- **Fix**: Added `border-radius: 10px` to `.btn`, `.btn-sm`, `.input`, `.opt`, `.card-box`, `.seed-box`, `.teaser-wrap`, `.becoming-row`; added `border-radius: 8px` to `.prog-bar`, `.prog-fill`, `.power-bar`, `.power-fill`, `.seed-str`, `.mbti-tag`; added focus shadow `box-shadow: 0 0 0 2px var(--accent-dim)` to `.input:focus`
- **Preserved**: Cinzel/IM Fell English fonts, ArcaneKey's unique visual personality, all existing variable mappings from app design system

### Build Status
- ✅ `npx vite build` — passes clean (532 kB JS, 10 kB CSS)
- ✅ Commit: `b083baf8` — "Build: responsive grid, ArcaneKey CSS polish, design system alignment"
- ⚠️ Git push — no remote configured (local commit only)

### Architecture Notes
- Git repo root is `/opt/data` (not `/opt/data/dyrne-built-terminal/`)
- `skills/.bundled_manifest` has root-owned permissions, can't be staged
- Build output goes to `/opt/data/dyrne-built-terminal-vite/dist/`, copied to `/opt/data/dyrne-built-terminal/` root
- Bottom nav: 5 tabs (Oracle, Practice, Grimoire, Tools, Dyrne)
- Full-screen apps (arcaneKey, natalChart, spreadDesigner, calibrator, cipher, keymanager, chat) get their own fixed header with back button
- `closeApp()` uses `prevScreen` state which tracks correctly through navigate/openApp transitions
