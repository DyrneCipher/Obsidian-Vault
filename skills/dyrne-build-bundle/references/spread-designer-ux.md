# SpreadDesigner UX Pattern

## The Rule
The spread designer is a **directed flowchart** (per spec §3), not a whiteboard, not a step builder, not a free-form canvas.

## Design View (Desktop/Tablet)
- React Flow canvas with custom node types
- Node visual grammar per spec:
  - Position/Clarifier/Anchor: rectangles, #7eb8c4 border
  - Shadow/Optional: rectangles, dashed border, #b088c4 / #4a4a62
  - Significator: rectangles, double border, #c4a84c
  - Branch: diamond, #c47070
  - Gate: diamond, #c4a882
  - Switch: diamond, #b088c4
- Edge types (13 total) with correct colors:
  - Sequential: solid #2a2a3d
  - Conditional true: solid #7eb888, label "YES"
  - Conditional false: dashed #4a4a62, label "NO"
  - Clarifies: dashed #7eb8c4
  - Opposes: dashed #c47070
  - Shadows: dashed #b088c4
  - Flows Into: solid #2a2a3d, arrow
  - Amplifies: solid #7eb888, double line
  - Root Cause: arrow backward, #c4a882
  - Resolution: arrow backward, #7eb888
  - Timing: arrow backward, #8a8a9a
  - Choice: dashed #8a8a9a
  - Mirror: dashed #8a8a9a
- Custom node component MUST include Handle components:
  ```tsx
  import { Handle, Position } from '@xyflow/react';
  // ...
  <>
    <Handle type="target" position={Position.Top} />
    <div>...</div>
    <Handle type="source" position={Position.Bottom} />
  </>
  ```
- Edge type picker on connect (dropdown, not free-text)
- Node detail panel on click: label, meaning, delete

## Layout View
- Grid of position cards as they'll appear during reading
- Shows card number, label, node type color

## Mobile
- Canvas is desktop-only
- Mobile gets: NL creation interface + static SVG preview
- Tap-to-run reading functionality

## Palette
- Grouped by category (Positions, Logic)
- Items show shape preview (rectangle/diamond) + color + name
- Template picker for starting from preset spreads

## Simulate Mode
- Generates test cards for each position
- Evaluates condition nodes
- Shows which optional nodes activated
- Shows what Dyrne would receive in prompt

## CSS Hygiene
When iterating on SpreadDesigner:
1. Find the last known-good CSS line: `grep -n "\.sd-hint" src/styles.css`
2. Truncate at that point: `head -N src/styles.css > /tmp/clean.css && mv /tmp/clean.css src/styles.css`
3. Append fresh styles
4. Never let old version CSS accumulate

## Lessons Learned
- v1 (linear step builder): Wrong — spec says flowchart
- v2 (accordion step builder): Wrong — spec says flowchart
- v3 (free-form whiteboard): Wrong — spec says "directed flowchart, not free-form node canvas"
- v4 (directed flowchart): Correct — matches spec §3
- "Looks the same" feedback: Incremental CSS tweaks that don't change the fundamental UX are not iterations. Each version must be visually and interactionally distinct.
- Read the spec BEFORE building. The spec clearly defines the visual grammar, node types, edge types, and interaction model.
