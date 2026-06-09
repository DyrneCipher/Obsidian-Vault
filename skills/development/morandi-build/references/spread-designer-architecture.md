# Spread Designer Architecture (Lessons Learned)

## The Spec Says

From `dyrne_cipher_product_spec_v3.md` §3:

> "The spread designer is a **directed flowchart**, not a free-form node canvas."
>
> "Rationale: tarot spreads have inherent directionality. There is usually a reading order, there are causal relationships between positions, and conditional logic creates branching paths. A flowchart paradigm makes this visible and natural."

## What NOT to Build

| Version | Approach | Why Wrong |
|---------|----------|-----------|
| v1 | Linear step builder (add/remove steps) | Too simple, no visual flowchart |
| v2 | Accordion card builder | Not a flowchart, no node graph |
| v3 | Free-form whiteboard with rough.js table | Spec says "NOT a free-form node canvas" |
| v3.5 | Hybrid React Flow + table | Confused metaphor, broken TS |

## What TO Build

**Directed flowchart with two views:**

### Design View (default)
- React Flow canvas (`@xyflow/react`)
- Custom node types with spec visual grammar:
  - Position nodes: rectangles, `#7eb8c4` border
  - Shadow nodes: rectangles, dashed border, `#b088c4`
  - Significator: rectangles, double border, `#c4a882`
  - Branch/Gate/Switch: diamonds, respective colors
- Edge types per spec (13 types):
  - Sequential: solid `#2a2a3d`
  - Conditional true: solid `#7eb888`, label "YES"
  - Conditional false: dashed `#4a4a62`, label "NO"
  - Clarifies/Opposes/Shadows/Amplifies/Root Cause/Resolution/Timing/Choice/Mirror: per spec
- Edge type picker appears on connect
- Node detail panel on click (label, meaning, delete)
- MiniMap, Controls, dark theme
- Palette grouped by Positions / Logic

### Layout View
- Grid of position cards as they'll appear during reading
- No logic nodes visible
- Tap to select, shows detail

### Key Interactions
- Double-click canvas → prompt for node type → create node
- Drag from node edge → create edge → prompt for type
- Right-click node → context menu: edit / add condition / delete
- Click node → show detail panel
- Cmd+drag → pan, scroll → zoom
- Select + Delete → remove node + attached edges

### Simulate Mode
Before publishing, simulate a draw:
1. Generate random test cards for each position
2. Evaluate condition nodes against test cards
3. Show which optional nodes activated/deactivated
4. Highlight which edges carried flow
5. Show what Dyrne would receive in the prompt

### Mobile
Canvas is web only. Mobile gets:
- NL creation interface (full functionality)
- Static SVG preview from SpreadGraph
- Tap-to-run reading functionality

### Node Detail Panel (per spec)
For Position nodes:
- Label (editable)
- Full meaning / prompt hint (editable)
- Activation rule: always | conditional
- Allow reversed: toggle
- Draw order: number input
- Reading weight: primary | secondary | contextual
- Prompt injection: free text

For Branch/Gate/Switch nodes:
- Condition type: dropdown from condition taxonomy
- Parameter: element to match, number threshold, etc.
- True/false branch labels

### Natural Language ↔ Canvas Sync
- Canvas → NL: debounced 300ms regeneration
- NL → Canvas: parse via Edge Function, diff against current graph
- Parse conflicts: "Keep your layout?" prompt

## Bundle Impact
- `@xyflow/react`: ~200KB added to bundle
- Total with Spread Designer: ~500KB
- Acceptable for web-only feature

## Files
- `src/SpreadDesigner.tsx` — Main component
- `src/styles.css` — Search for "SPREAD DESIGNER v4" section
- `src/lib/spread-engine.ts` — Execution engine
- `src/lib/spread-presets.ts` — 7 preset spreads

## CSS Management
When rewriting SpreadDesigner CSS:
1. `grep -n "SPREAD DESIGNER\|sd-\|spread-node\|layout-" src/styles.css` to find all related styles
2. Truncate old versions: `head -N src/styles.css > /tmp/sc.css && mv /tmp/sc.css src/styles.css`
3. Append new CSS cleanly
4. NEVER let old versions accumulate
