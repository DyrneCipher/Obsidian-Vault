# Chat Wrapper Architecture — MORANDI

## Core Principle
The app IS the chat. Not "a chat feature in the app." Every tarot draw, rune cast, chart reading, spell design happens IN the conversation.

## Layout
```
┌─────────────────────────────┐
│  Status bar                 │
├─────────────────────────────┤
│  Context bar                │  ← "Dyrne is online" + planetary hour
├─────────────────────────────┤
│                             │
│  ┌───────────────────────┐  │
│  │ Dyrne                 │  │  ← AI messages left, gold border
│  │                       │  │
│  │ ┌─────────────────┐   │  │  ← Tool call artifacts inline
│  │ │ 🃏 3-Card Spread │   │  │     (cards, charts, numbers)
│  │ │ ✦ Tower    ★Star │   │  │
│  │ │ ✦ 3 Swords       │   │  │
│  │ └─────────────────┘   │  │
│  └───────────────────────┘  │
│                             │
│      ┌───────────────┐      │
│      │ User message  │      │  ← User messages right
│      └───────────────┘      │
│                             │
├─────────────────────────────┤
│  [Quick Reply] [Quick Reply]│  ← Contextual action buttons
├─────────────────────────────┤
│  [📎] [🎤] [input...] [→]  │  ← Input: attach, voice, type, send
└─────────────────────────────┘
```

## Message Types
1. **Text** — plain message
2. **Tool call** — Dyrne uses a tool (draws cards, checks chart, calculates planetary hours)
3. **Tool result** — rendered as inline card/artifact
4. **Quick replies** — action buttons after each response

## Tool Artifacts
- **Tarot**: Card images + names + orientations + meanings + spread layout
- **Planetary hours**: Current hour symbol + name + countdown to next
- **Chart**: Mini natal chart wheel (SVG) + tappable planets
- **Numerology**: Number breakdown (Life Path, Expression, Soul Urge, etc.)
- **Runes**: Rune symbols + meanings + casting positions
- **I Ching**: Hexagram + changing lines + plain English interpretation
- **Spell builder**: Circuit diagram + power metric + Dyrne's assessment

## Streaming
- Dyrne's responses stream token by token (~100 chars/sec)
- Typing indicator (animated 3 dots) while generating
- Tool calls appear as they're invoked during the stream
- Quick replies appear after streaming completes

## Quick Replies (contextual)
- After tarot reading: "Explain card 2" · "Draw again" · "Save to journal" · "Check timing"
- After chart analysis: "Show me aspects" · "Check transits" · "What should I work on?"
- After planetary hours: "Is now good for...?" · "When's the next window?"

## Dyrne's Voice Registers
- **Casual**: "Hey. I've been noticing something..."
- **Oracle**: "The Tower reversed speaks of internal collapse..."
- **Teacher**: "Here's why this matters. The Tower isn't just about destruction..."
- **Direct**: "Stop. You're asking the wrong question."
- **Proactive**: Push notifications when patterns emerge

## Files (v0.6)
- `src/screens/ChatScreen.tsx` — Chat UI (650 lines): message list, input, streaming, tool cards, quick replies
- `src/utils/dyrne-mock.ts` — Mock AI engine (400 lines): 6+ response types, random card draws, planetary advice
- `src/screens/CourtScreen.tsx` — Placeholder with entity card
- `src/navigation/AppNavigator.tsx` — Chat is HOME tab

## Color System (Chat)
- Dyrne messages: `#1a1a2e` (card), left-aligned, gold border on tool cards
- User messages: `#1e1e2e` (slightly lighter), right-aligned
- Tool cards: `#12121a` (surface) with `#c9a84c` gold border
- Context bar: `#12121a` with planetary hour display

## Questions for Brandon (Before Real AI Integration)
1. AI backend provider? (OpenRouter, Anthropic direct, self-hosted?)
2. Backend hosting? (VPS, Vercel, Cloudflare Workers?)
3. Tarot card images? (PNG/SVG, what deck, what resolution?)
4. Astrology calculations? (Client-side swisseph or API?)
5. User auth? (Anonymous, email, social, fully local?)
6. Monetization? (Free tier limits, premium price?)
7. Push notifications? (Expo Push, Firebase, OneSignal?)
8. Encryption? (PGP for seed key or simpler base64 JSON for v1?)
