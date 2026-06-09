# SelfGazer & Labyrinthos UX Research (2026-06-22)

## Selfgazer (selfgazer.com)

**Tech stack:** Next.js + Tailwind CSS, PWA (Progressive Web App)

### Key UX Patterns

1. **"Add to Home Screen" Interceptor**: First interaction is a PWA install prompt.
2. **Contained Modal System**: Readings are contained modal experiences.
3. **Loading States**: Explicit "Loading..." holding states during calculation.

### What to Steal
- The "contained experience" model: hide nav during readings
- Loading states: show "SCANNING..." during ephemeris
- PWA install prompt (Dyrne-fied: "Install Terminal")

---

## Labyrinthos (labyrinthos.co)

**Tech stack:** React Native + Expo

### Key UX Patterns

1. **Card Selection**: Shows all 78 card backs pre-shuffled. User TAPS to choose.
2. **Learning-First**: Flashcards, quizzes, progress tracking.
3. **70+ Spreads**: Browsable by category/topic.

### What to Steal
- Card-back-tap-to-reveal pattern
- Spread browser with categories

### What to Reject
- "User selects cards" model (Dyrne uses CSPRNG)
- Learning-first positioning (Dyrne is operative-first)

---

## Competitive Gap

Neither competitor combines AI chat wrapper + CSPRNG + multi-tool + operative identity. Dyrne's moat is the combination.
