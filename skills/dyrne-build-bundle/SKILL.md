---
name: dyrne-build-bundle
description: "Dyrne Build Workflow: planning + coding + testing + vault sync"
version: 1.0.0
metadata:
  hermes:
    category: dyrne-operations
---

# Dyrne Build Bundle

Loads the skills needed for a full build/deploy workflow.

## Bundled Skills
- plan — write markdown plan before executing
- software-development — coding patterns, debugging, testing
- github — PR workflow, code review, CI/CD
- vault-reconciliation — git sync to vault

## Procedure
1. **Plan** — `/plan [request]` to write implementation plan. Don't skip this.
2. **Code** — follow TDD where applicable. Use `execute_code` for batch operations.
3. **Test** — verify before committing. Run the test suite.
4. **Review** — `/request-code-review` for security scan + quality gates.
5. **Commit** — vault reconciliation.

## Rules
- Never `cd path && command` — use `workdir` parameter
- Always `read_file` not `cat`, `search_files` not `ls`
- Front-load context in prompts — be specific
- **Mobile-first, guided UX by default.** Raw canvases/tools (React Flow, node graphs, config editors) are NEVER the default interface. Default to step-by-step/wizard flows. Advanced/canvas mode = opt-in toggle only. Brandon rejected raw React Flow as "not intuitive at all."
- Build position/meaning editors as accordion cards on mobile — tap to expand, inline editing, gold border on active.
- Prefer template pickers over blank-canvas starts. Users should modify, not create from zero.
- **SpreadDesigner exception:** The spread designer IS a directed flowchart canvas (per spec §3), not a step builder. But mobile gets NL creation + static SVG preview, NOT the canvas. The canvas is desktop-only. Always provide a "Canvas" toggle, not the canvas as default on mobile.

## References
- `references/spread-designer-ux.md` — Mobile-first node editor pattern, CSS class map, SpreadGraph output format
- `references/component-patterns.md` — Shared UI component patterns (panels, glassmorphism, top bars, tags)
