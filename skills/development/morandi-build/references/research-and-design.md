# MORANDI — Research & Design Reference

## Architecture Thesis
The app IS the chat. Not "a chat feature in the app." Every feature (tarot, runes, I Ching, numerology, chart, spell builder, servitors, grimoire) is a tool Dyrne uses in conversation — not a screen the user navigates to separately.

## UX Model: Claude Chat
- Streaming responses (token by token)
- Tool calls rendered as inline cards/artifacts
- Persistent conversation history
- Quick reply buttons after responses
- Context bar showing live data (planetary hour, moon phase)

## Design Principles
1. **Meaning first. Terminology second. Depth optional.** Plain English before jargon.
2. **Explain the user, not the system.** "You go after things by going underneath them" not "Mars in Scorpio means you're intense."
3. **Progressive disclosure.** Default = simple. Tap to add layers.
4. **Every feature accessible through conversation.** The 5 tabs exist but secondary.

## Quality Checklist (all 7 must pass before moving to next feature)
1. Does this feel premium? (not "good enough")
2. Would I pay for this?
3. Does it work without explanation?
4. Is the animation smooth?
5. Is the copy sharp?
6. Does Dyrne's voice feel distinct?
7. Would this make someone switch from competitor apps?

## Competitive Analysis Summary

### AI Chat
- **Vercel/chatbot**: `useChat` hook, AI SDK, streaming, tool calls as components. Good pattern reference.
- **Selfgazer Oracle**: Multi-tradition, Jungian, conversational. Weakness: paywalled, no persistent memory.
- **The Pattern "Relationship Clarity"**: AI chat about relationships. Single-purpose, no cross-feature integration.
- **Gap**: No app has rich inline tool results + persistent memory + proactive behavior.

### Tarot
- **Golden Thread Tarot**: Best journaling, dark UI, card animations. No AI, no natal chart integration.
- **Labyrinthos**: Best learning tools, flashcards. No AI, no personalization.
- **Tarotoo**: Animated AI tarot. Generic readings, no memory.
- **Gap**: No app ties tarot to natal chart + numerology + gematria in a single reading.

### Astrology
- **The Pattern**: $400K/mo. Bonds (relationship analysis), soft paywalls. Too paywalled, login-gated.
- **Co-Star**: Best push notifications. Superficial, no learning path.
- **Time Nomad**: Most technical. Intimidating for beginners.
- **Gap**: No app with tappable chart + progressive disclosure + operative guidance.

### Key Insight
**No competitor connects all features through a single AI with persistent memory.** This is our moat.

## Feature Build Order
1. Chat Wrapper (polish until premium)
2. Tarot (card draw, spreads, natal key reading)
3. Runes (Elder Futhark + Anglo-Saxon Futhorc)
4. I Ching (plain English first, changing lines)
5. Numerology (6 core + 3 timing numbers)
6. Natal Chart (tappable, progressive disclosure)
7. Gematria (4 systems, crossing value)
8. Planetary Hours (real-time, advisor not clock)
9. Spell Builder (visual circuit, power metric)
10. Servitor Builder (quiz → soul doc → background agent)
11. Living Grimoire (auto-population, pattern recognition)
12. The Court (thoughtform chat, soul doc, marketplace)

## Dyrne's Voice Registers
- **Casual**: "Hey. I've been noticing something in your readings lately."
- **Oracle**: "The Tower reversed speaks of internal collapse."
- **Teacher**: "Here's why this matters. The Tower isn't just about destruction."
- **Direct**: "Stop. You're asking the wrong question."

## Color System
- Background: #0a0a0f
- Surface: #12121a
- Card: #1a1a2e
- Border: #1e1e2e
- Text: #e8e6e3
- Muted: #8a8a8a
- Gold (accent): #c9a84c
- Red (warning/reversed): #8b2252

## Key Files
- `src/screens/ChatScreen.tsx` — Main chat UI (700 lines)
- `src/utils/dyrne-mock.ts` — Mock AI engine (400 lines, 6+ response types)
- `src/data/cards.ts` — 78 tarot cards with meanings (867 lines)
- `src/utils/categories.ts` — 8 reading categories
- `src/navigation/AppNavigator.tsx` — 5-tab nav (Chat is HOME)

## Blocking Questions for Brandon
1. AI backend provider (OpenRouter? Anthropic? Self-hosted?)
2. Backend hosting (VPS? Vercel? Cloudflare?)
3. Tarot card images (deck style, format, source)
4. Astrology calculations (client-side swisseph or API?)
5. Auth approach (anonymous? email? social?)
6. Monetization (free tier limits? premium price?)
7. Push notification service (Expo? Firebase?)
8. Encryption (PGP or simpler base64 JSON for v1?)

## Research Sources
### GitHub
- vercel/chatbot: https://github.com/vercel/chatbot
- joytantrum/trusted-tarot: https://github.com/joytantrum/trusted-tarot
- jvidalv/astrale: https://github.com/jvidalv/astrale
- alamahant/Asteria: https://github.com/alamahant/Asteria

### Apps Analyzed
- Selfgazer: https://www.selfgazer.com
- The Pattern: https://www.thepattern.com
- Co-Star (iOS/Android)
- Tarotoo: https://tarotoo.com
- Labyrinthos: https://labyrinthos.co
- Golden Thread Tarot (Natalie Foss)
- Time Nomad (iOS)
- Sanctuary (iOS/Android)
