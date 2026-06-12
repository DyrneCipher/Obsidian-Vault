# Dyrne Built Terminal — Build Session Notes

## Session Date: 2026-06-12
## Commit: f75453e — `feat: spread labels, profile quiz, responsive grid, reading pipeline`

---

## Changes Made

### 1. Spread Builder — Aspect Labels & Touch Improvements
**File:** `src/screens/SpreadEditor.jsx`

- Added text labels on aspect connection lines showing the aspect type (Flow, Tension, Resonance, Fusion)
- Labels rendered at midpoint of each connection line using SVG `<text>` elements
- Increased touch target size from 44px to 52px for position nodes
- Added `onTouchStart` handler for better mobile drag initiation
- Added `touchAction: 'none'`, `userSelect: 'none'`, `WebkitUserSelect: 'none'` to prevent browser interference
- Added `pointerEvents: 'none'` on inner text to prevent drag interception

### 2. Profile Quiz — "Other" Mode Creates Profiles
**File:** `src/App.jsx`

- Modified `handleKeyGenerated` to detect `quizMode === 'other'` from ArcaneKey results
- When "other" quiz completes, creates a new profile with the person's name, DOB, and relationship
- If a profile with the same name already exists, updates it instead
- First "other" profile becomes main if no main profile exists
- Uses `crypto.randomUUID()` for profile IDs
- Properly integrates with existing `syncProfiles` state management

### 3. Grid View — Responsive 12-Tool Layout
**File:** `src/screens/Home.jsx`, `src/styles/index.css`

- Added `.tools-grid` class to the tools container
- Added CSS media query: at 380px and below, grid switches from 3 columns to 2 columns
- Prevents text truncation and touch target overlap on small screens

### 4. Consistency — ArcaneKey CSS Variables
**File:** `src/screens/ArcaneKey.jsx`

- Replaced hardcoded color values in embedded CSS with references to main stylesheet CSS variables
- Changed `:root` scope to `.arcane-root` to avoid polluting global CSS variables
- Mapped: `--gold` → `var(--accent)`, `--surf` → `var(--surface)`, `--brd` → `var(--border)`, etc.
- Theme switching (dark/hacker/light) now affects the ArcaneKey quiz
- Renamed `.wrap` class to `.arcane-root` to match new scope

### 5. Reading Pipeline — Two-Pass Integration Fix
**File:** `src/screens/ReadingOutput.jsx`, `src/screens/Tarot.jsx`

- Fixed `reading` prop handling: ReadingOutput now normalizes the prop to handle both array (paragraphs) and object shapes
- Added `generateAiReading` function in Tarot.jsx that calls OpenRouter API to generate reading paragraphs
- Added "✦ Generate Full Reading" button that appears after all cards are revealed
- Added "Regenerate Reading" button after initial generation
- Passes AI-generated paragraphs to ReadingOutput for Pass 2 (Transmission) display
- Pass 1 (Operational Note) always shows from card data; Pass 2 shows from AI generation
- Fixed `reset()` in Tarot.jsx to clear `aiReading` and `aiReadingLoading` states

### 6. Navigation — Back Button Consistency
**File:** `src/App.jsx`

- Modified `navigate()` to also set `prevScreen` (previously only `openApp()` did)
- Ensures back buttons on full-screen apps return to the correct previous screen
- Affects all navigation: bottom nav tabs, tool buttons, spread selection

### 7. Numerology — mainProfile Usage (Verified ✓)
**File:** `src/screens/Numerology.jsx` — Already correctly implemented

- Uses `mainProfile?.birthDate || seedKey?.dob` for DOB
- Uses `mainProfile?.fullName || mainProfile?.displayName || seedKey?.n` for name
- No changes needed

### 8. Onboarding Questions (Verified ✓)
**File:** `src/screens/ProfilesScreen.jsx` — Already correctly implemented

- 3 open questions (whatBroughtYou, cardThatStuck, whatDoYouWant) in ProfileForm
- Shown only during profile creation (not editing)
- Saved to `onboardingAnswers` in profile data
- `onboardingCompleted` flag set when any question has an answer

---

## Build Status
- ✅ Build passes clean (56 modules, 2.61s)
- ✅ Pushed to GitHub: `f75453e`
- ⚠️ Chunk size warning (530KB) — consider code-splitting for future optimization

## Remaining Future Work
- Code-splitting with dynamic imports to reduce bundle size
- Add transition animations between screens
- Consider adding haptic feedback on mobile for card reveals
- Add reading history per profile
- Add share/export for readings
