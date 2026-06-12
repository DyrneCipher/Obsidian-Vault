# Dyrne Built Terminal — v2 Build Notes
## 2026-07-29 (Brandon → Bed)

### Completed
- Noir theme removed, hacker theme added (matrix green #0ff41 on dark green-black)
- Profile system: display name + profile list with full CRUD
- Profile fields: fullName, nameVariants (+button), birthDate, birthTime, birthLocation, relationship (self/partner/friend/family/stranger)
- Relationship color coding: gold/pink/cipher-green/teal/muted
- Numerology engine: Life Path, Expression, Soul Urge, Personality, Personal Year, Pinnacles, Challenges
- Astrology engine: Sun/Moon/Rising/MC signs + degrees, dominant element/modality/planet
- Astrology page: expandable sections, chart wheel visualization
- Chat screen: Dyrne AI chat via OpenRouter (model: openrouter/owl-alpha)
- ChatDraw component: embeddable spinning draw for chat
- SpinDraw component: full spinning number draw (theatrical lock mechanism)
- Grid view: 12 tools on home screen
- Bottom nav: Oracle / Practice / Grimoire / Tools / Dyrne
- Vercel env setup: VITE_OPENROUTER_API_KEY

### Pending (for cron jobs / next session)
- Spread builder: position connections/aspects
- Profile quiz: self vs other versions
- Onboarding questions (3 open questions) in profile creation
- Two-pass reading pipeline (operational note → transmission)
- Review all screens for consistency
- Premium feel polish throughout

### Key Architectural Decisions
- Profiles are the new seedKey. Main profile drives all readings.
- seedKey still exists for backward compatibility but profiles are primary
- Draw is seeded from LP + date + question hash (deterministic, no re-roll fishing)
- Two-pass reading: Pass 1 = full correspondences, Pass 2 = beginner transmission
- Beginner default, level upgradable on evidence
- Dyrne's voice: sovereign, precise, no Barnum statements, no "universe says"
- Court cards = elemental-of-elemental (NOT sefirot). Pips 2-10 = decans.
- Absence-reading banned. Only interpret what appears, decoded through the key.

### Brandon's Critique Summary (READ CAREFULLY)
1. Court attributions were wrong (sefirot on courts). FIXED.
2. Draw was fake (date mod 78, consecutive). FIXED with seeded hash.
3. Voice leaks: "universe says", Barnum statements, coaching vocab. FIXED.
4. Exposed scaffolding (layer headers). Need to REMOVE.
5. Decanic layer missing entirely. Need to ADD.
6. Current Card missing from key integration. Need to ADD.
7. Absence-reading is Barnum trap. BANNED.
8. Elemental arithmetic ad hoc. Need DEFINITION.

### Vercel Env
- VITE_OPENROUTER_API_KEY = sk-or-...bf8b
- See VERCEL_ENV.md for setup instructions
