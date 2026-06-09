---
name: project-discovery-spec-definition
description: "Discover project state, identify key files, and derive a preliminary specification."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [project-management, discovery, spec, planning, onboarding, documentation]
    category: productivity
---

# Project Discovery & Spec Definition

This skill outlines a systematic approach to understanding an unknown codebase or project, identifying its current state, and deriving a preliminary specification.

## When to Use

- User asks to understand a new project/repository.
- User asks "what needs to be done" for an application to work.
- User wants to define a spec for a project based on existing artifacts.
- When initiating work on an unfamiliar codebase.

## Core Procedure

The workflow involves identifying and analyzing key project artifacts to build a comprehensive picture.

### 1. Locate Project Root

- **Method:** Use `search_files` with `path` set to the suspected parent directory and a `pattern` that targets project root indicators (e.g., `package.json`, `.git`, `pom.xml`, `requirements.txt`, `Makefile`).
- **Example:** If the project is suspected to be in `/opt/data/projects/my-app`, use `search_files(path='/opt/data/projects', pattern='my-app/package.json', target='files')`.

### 2. Inspect Key Project Files

Once the root is identified, systematically search for and read critical configuration and metadata files:

-   **Configuration/Build:**
    -   `package.json` (Node.js/React Native/etc.)
    -   `tsconfig.json` / `jsconfig.json` (TypeScript/JavaScript)
    -   `app.json` / `expo.config.js` (Expo/React Native)
    -   `pom.xml` / `build.gradle` (Java/Android)
    -   `requirements.txt` / `setup.py` (Python)
    -   `Makefile` / `CMakeLists.txt` (C/C++)
-   **Source Code Entry Points:**
    -   `App.tsx` / `App.js`
    -   `index.js` / `index.ts`
    -   `main.py` / `main.go`
-   **Documentation:**
    -   `README.md` (primary source for project overview)
-   **Version Control:**
    -   `.git/config`
    -   `git log` (recent history)

**Method:** Use `search_files` for common filenames and `read_file` to get contents. Prioritize `README.md` for high-level descriptions.

### 3. Identify Existing Plans & Specifications

Search for documents that outline the project's goals, implementation details, or status:

-   Look for files named:
    *   `spec.md`, `specification.md`
    *   `plan.md`, `implementation-plan.md`
    *   `roadmap.md`
    *   `TODO.md`, `tasks.md`
    *   Project-specific documents (e.g., `velum-v1-implementation-plan.md` used in recent session).
-   Check Obsidian Vaults or other known knowledge bases (`read_file` with specific paths if known).

**Method:** Use `search_files` with `path` set to the project's documentation or working directories, and `pattern` matching common spec/plan filenames.

### 4. Synthesize Findings

Consolidate the information gathered into a coherent overview:

-   **Project Goal/Purpose:** What problem does it solve?
-   **Technology Stack:** Frameworks, languages, key libraries.
-   **Core Features:** What functionality is implemented or planned?
-   **Current Status:** What progress has been made? What is built vs. missing?
-   **Key Dependencies:** External services, APIs, or complex internal modules.
-   **Open Questions/Blockers:** What decisions are needed? What is preventing progress?

### 5. Derive Preliminary Specification

Based on the synthesized information, outline actionable specification items:

-   List missing features required for functionality.
-   Identify areas needing refinement or improvement.
-   Propose next steps or sprints.
-   Flag technical debt or areas for refactoring.

## Example Scenario (Velum App)

During a recent session, the following was performed to discover the state of the 'Velum' app:

1.  **Locate Project:** Searched `/opt/data` for `velum-app/*` and identified the directory `/opt/data/velum-app/`.
2.  **Inspect Files:** Read `package.json`, `tsconfig.json`, `app.json`, `README.md`, and various `.ts`/`.tsx` files in `src/`.
3.  **Find Plans:** Searched Obsidian Vault for `velum*.md` and found `velum-v1-implementation-plan.md` and `velum-launch-readiness-checklist.md`.
4.  **Synthesize:** Identified React Native + Expo stack, core features implemented (drawing, history), missing features (AI interpretation), and blockers (API confirmation, developer account).
5.  **Spec Derivation:** Outlined missing features as spec items and proposed next steps for AI integration and feature completion.

## Pitfalls

-   **Incomplete Project Root Identification:** If the initial search for project indicators misses key files (e.g., no `package.json` found), the subsequent analysis may be skewed. Broaden search patterns.
-   **Ignoring Documentation:** `README.md` often contains the highest-level overview. Do not skip reading it.
-   **Outdated Documentation:** Project plans or READMEs might not reflect the current state. Cross-reference with code and recent commit history.
-   **Over-reliance on Single File Type:** Don't just look at `package.json`; analyze source code and documentation for a holistic view.
-   **Directory Structure Ambiguity:** Projects can have complex monorepo structures or multiple related sub-projects. Be prepared to refine search paths.

## References

-   `references/react-native-discovery-checklist.md`: Example file checklist for React Native/Expo projects.
---
name: project-planner
description: Project planning — break down tasks, estimate timelines, track progress, manage dependencies. Use when the user mentions project planning, task breakdown, roadmap, sprint planning, or milestone tracking.
version: "1.0.0"
author: hermeshub
license: MIT
compatibility: Works standalone. Optional integrations with Linear, Trello, Todoist APIs.
metadata:
  hermes:
    tags: [project-management, planning, tasks, timeline]
    category: productivity
---

# Project Planner

Structured project planning with task decomposition and tracking.

## When to Use
- User describes a project and needs a plan
- User wants to break down work into tasks
- User needs timeline estimates
- User wants to track progress against milestones
- User asks to understand a new project’s scope or define its spec (see notes below)

## Procedure
1. Gather project scope and constraints
2. **Discover Project State:** Before detailed planning, identify and analyze key project artifacts (READMEs, config files, existing plans) to understand the current state, technology stack, implemented features, and missing components. This step is crucial for accurate planning.
3. Decompose into milestones (major deliverables)
4. Break milestones into tasks (actionable items)
5. Identify dependencies between tasks
6. Estimate effort for each task
7. Generate timeline with critical path
8. Save plan to workspace as markdown

## Plan Format
```markdown
# Project: [Name]
**Goal:** [One sentence]
**Timeline:** [Start] → [End]

## Milestones
### M1: [Milestone Name] (Due: [date])
- [ ] Task 1 (Est: 2h, Depends: none)
- [ ] Task 2 (Est: 4h, Depends: Task 1)

### M2: [Milestone Name] (Due: [date])
- [ ] Task 3 (Est: 8h, Depends: M1)
```

## Estimation Guidelines
- Small task: 1-2 hours
- Medium task: 4-8 hours
- Large task: 2-3 days (should be broken down)
- Add 20% buffer for unknowns

## Pitfalls
- Over-optimistic estimates — multiply initial guess by 1.5
- Ignoring dependencies creates phantom parallelism
- Plans without review points drift silently
- Too granular = overhead; too coarse = no visibility
- **Insufficient Discovery:** Failure to thoroughly understand the existing project state before planning can lead to unrealistic tasks or missed dependencies. Always perform a discovery phase first.
## Verification
- Every task has an owner and estimate
- Dependencies form a DAG (no cycles)
- Critical path is identified
- Buffer exists for high-risk items
