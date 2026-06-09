# Technical Patterns — Dyrne Terminal Build Notes

## Stack
- **Vite + React + TypeScript** (NOT Expo)
- **PWA** with manifest.json
- **localStorage** for persistence (NOT AsyncStorage)
- **Pure TypeScript** for all calculations
- `@xyflow/react` (React Flow) — MIT licensed, for SpreadDesigner. Lazy-load (~200KB).
- **SVG** for chart wheel and icons

## Bundle Budget
- Target: under 300KB for main chunk
- Current: ~501KB total (React Flow loaded synchronously)
- **TODO**: Lazy-load SpreadDesigner via React.lazy() to get main chunk back under 300KB

## Project Structure
```
/opt/data/dyrne-terminal-clean/
├── src/
│   ├── App.tsx                      # Main app shell (~300 lines)
│   ├── styles.css                   # Operative OS theme
│   ├── main.tsx                     # React entry
│   ├── ReadingTable.tsx             # Unified tarot (SpreadGraph execution)
│   ├── SpreadDesigner.tsx           # React Flow canvas
│   ├── components/
│   │   └── BackgroundCanvas.tsx     # Latent Cathedral shader (6 presets)
│   └── lib/
│       ├── storage.ts, profile.ts, numerology.ts
│       ├── tarot.ts, natal-chart.ts, chart-meanings.ts
│       ├── daily.ts, grimoire.ts
│       ├── spread-engine.ts         # SpreadGraph compilation + execution
│       └── spread-presets.ts        # 7 preset SpreadGraphs
├── public/ (manifest.json, icons)
├── index.html, package.json, tsconfig.json
```

## SpreadGraph System (Tarot Engine)

All tarot spreads are SpreadGraph objects — directed graphs with typed nodes and edges.

### Key Types
- SpreadGraph: { id, name, description, version, nodes[], edges[], cardCount, minCards, maxCards, category, tags[] }
- SpreadNode: { id, type, label, meaning, x, y, active, activationRule, allowsReversed, significatorSlot }
- SpreadEdge: { id, from, to, type, weight, label? }

### Node Types
- Position: position, significator, clarifier, shadow, multi_draw, optional, anchor, resolution, open
- Logic: branch (if/else), gate (conditional pass), switch (multi-route), loop (draw until), counter, delay, sequence
- Group: group_in, group_out

### Edge Types
- Control flow: sequential, conditional_true, conditional_false, switch_route, loop_back, skip, terminate
- Relationship: clarifies, opposes, flows_into, shadows, amplifies, root_cause, resolution, timing, choice, mirror

### Execution Pipeline
1. compilePlan(graph) — BFS traversal, activation rules, ordered positions, draw count
2. executeSpread(graph, cards, reversed, birthCtx) → maps cards to positions, dignities, timing, assembly context
3. ReadingTable renders: cards on table, condition paths, dignities, physical entry mode

### Preset Library (7 spreads)
| Spread | Cards | Conditionals | Notes |
|--------|-------|-------------|-------|
| Single | 1 | No | Simplest |
| Three Card | 3 | No | Past/Present/Future |
| Celtic Cross | 10 | No | Full picture, relationship edges |
| Shadow | 2–4 | Yes (branch) | Suit match → integration; reversal → wound |
| Elemental Diagnosis | 5–9 | Yes (switch) | Element counter → dominant clarifier |
| Decision Cross | 3–5 | Yes (gate) | Major → timing; hostile → hidden factor |
| Pattern Interrupt | 3–4 | Yes (loop) | Pattern match → extra draw |

### Storage
- User spreads: localStorage['dyrne.user_spread_graphs'] (SpreadGraph[])

## Git + Deployment
- Repo: DyrneCipher/dyrne-terminal-v2 (private, master)
- git -C "/path" never cd /path && git; commit + push after every feature
- Server: python3 -m http.server 3080; Tunnel: npx localtunnel --port 3080 --subdomain dyrne-terminal

## License-Safe Dependencies
- Vite, React, TS, @xyflow/react: MIT
- NEVER install AGPL/GPL/SSPL without approval; Swiss Ephemeris is AGPL

## Known Quirks
- write_file double-escapes {} in JSX — use patch mode or terminal heredoc for large TSX
- tsc node_modules errors are false positives — trust vite build
- draw(count: 1 | 3 | 5) — cast: Math.min(Math.max(n,1),10) as 1|3|5
- Card: use card.arcana === 'major'; NO number or zodiac fields
- Correspondence: has colors[] NOT intents[]
- >3 overlapping patches on one file → rewrite cleanly instead
- BackgroundCanvas: 6 presets, canvas 2D, ~12KB; future: video backgrounds
