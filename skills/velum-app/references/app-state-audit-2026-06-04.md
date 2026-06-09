# Velum App State Audit — 2026-06-04

## What's Actually Implemented

### Working (real logic, not stubs)
- **CSPRNG card drawing** — expo-crypto getSecureRandomBytes, secureShuffle
- **78-card tarot DB** — upright/reversed meanings, keywords, futhorc
- **Spread engine** — 7 spreads with position roles and lenses
- **Tarot draw flow** — setup → shuffle → reveal → result with position readings
- **Spread synthesis** — Major Arcana detection, suit analysis, reversal count
- **Local storage** — reading history persistence
- **Chat screen** — local fallback responses (no AI backend)
- **Astrology engine** — natal chart calculation (Sun-Pluto, houses, aspects)
- **Numerology engine** — life path, expression, soul urge, personality, maturity
- **Runes** — Elder Futhark data
- **I Ching** — hexagram data
- **Gematria** — multiple calculation systems
- **Navigation** — 5-tab (Chat/Journal/Tools/Court/Profile) + stack-based tool screens

### Stub/Placeholder (UI only, no real logic)
- ToolRunes, ToolIChing, ToolNumerology, ToolGematria — have UI but minimal calculation display
- ToolSpellBuilder, ToolServitorBuilder — quiz/skeleton only
- ToolSigil, ToolSeedKey, ToolGrimoire — placeholder screens
- ToolPhysicalSpread — manual card entry UI, no spread logic
- CourtScreen — entity cards placeholder
- ProfileScreen — settings skeleton

### Not Implemented
- Seed key system (DYRNE-2 format)
- User profiles / accounts
- Backend (Supabase or other)
- Payment / Arcane Key
- ARG system
- Real AI backend integration
- Push notifications
- Spread designer (directed flowchart)
- Correspondence oracle
- Working log with pattern recognition
- Materia medica

## Spec Gap Analysis

The product spec (dyrne_cipher_product_spec_v3.md) defines 15 sections. Rough completion: ~15% of V1 spec.

## Codebase Health
- 19 screen files, most under 50 lines (stubs)
- Core utils (draw.ts, spread-engine.ts) are solid
- No TypeScript errors in current build
- Bundle: ~522KB
- All tool screens wired in AppNavigator

## Companion Spec Documents
- dyrne_cipher_product_spec_v3.md — Full product spec (15 sections)
- spread_designer_taxonomy.md — Spread designer node/edge/operation taxonomy
- spell_sigil_builder_taxonomy.md — Spell builder & sigil builder full taxonomy

## Recommended Next Steps (per spec V1 build order)
1. Seed key generation (identity quiz → DYRNE-2 key)
2. Deep reading with timing snapshot
3. Correspondence oracle
4. Grimoire auto-populate from readings
5. Connect real AI backend (needs API key decision)
