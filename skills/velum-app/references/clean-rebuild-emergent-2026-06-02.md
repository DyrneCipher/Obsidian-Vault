# Clean Rebuild + Emergent-Style Discipline — 2026-06-02

## Trigger
Use this when Brandon says the current Dyrne Terminal / Velum app is too broken, white-screening, or should be scrapped and rebuilt with Emergent-quality discipline.

## User corrections captured
- Do **not** ask Brandon to choose when he has already given a standing autonomous directive.
- If Brandon says he is going to bed, proceed independently and leave factual notes.
- Do **not** narrate fixes or “servitor” work as completed unless the code was actually changed and verified.
- Dyrne’s voice must be warm, not cold. Terminal styling is allowed; emotional absence is not.
- Build quality should follow Emergent-style discipline: source-of-truth extraction, frontend-first aha moment, verification gates, and factual reporting.

## Source-of-truth artifacts from this session
- Product doc extracted to: `/opt/data/dyrne-rebuild-night/product-features.md`
- Condensed product spec: `/opt/data/dyrne-rebuild-night/product-spec-summary.md`
- Emergent prompt repo clone: `/opt/data/dyrne-rebuild-night/system-prompts-and-models-of-ai-tools/`
- Emergent principles: `/opt/data/dyrne-rebuild-night/emergent-build-principles.md`
- Rebuild plan: `/opt/data/dyrne-rebuild-night/rebuild-plan.md`
- New clean app directory: `/opt/data/dyrne-terminal-clean/`

## Durable build lesson
For phone-testable MVP stability, a Vite + React + TypeScript PWA can be the right clean-room rebuild target when Expo web/native dependency drift is consuming the session. This is not a permanent rejection of Expo/native; it is a vertical-slice strategy: prove the product and UX first, then wrap or port native later.

## Minimum rebuild order
1. Handshake/profile/seed key.
2. Chat home with warm local Dyrne fallback.
3. CSPRNG tarot draw + journal.
4. Numerology profile dashboard.
5. AI provider contract.

## Verification gates before reporting “done”
- `npm install` succeeds.
- Build/typecheck succeeds.
- App serves HTTP 200 locally.
- Browser loads root route with no fatal console errors.
- Mobile viewport can complete handshake.
- Chat responds locally.
- Tarot draw saves to journal.
- Reload preserves profile/journal.
- Work committed.

## Reporting pattern
Use short factual status:
- Built: actual files/features changed.
- Verified: exact command/browser check.
- Commit: hash or “not committed yet”.
- Next: next concrete step.

Avoid elaborate identity language when the user is debugging. Warmth is care + clarity, not performance.
