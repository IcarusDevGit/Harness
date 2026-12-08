---
name: scaffold
description: Create the complete code architecture before implementation for an active OpenSpec change. Generates real stubbed source files with imperative section comments for new modules, keeps existing files non-breaking, and writes openspec/changes/<name>/scaffold.md with a Mermaid phase diagram and explicit justifications for every architectural decision. Run optionally after opsx-propose and before /tests or opsx-apply.
---

# Harness `/scaffold` — Pre-Implementation Architecture Scaffolding

Expose the entire code architecture, module structure, interfaces, and step-by-step execution flow for human review **before** any business logic is implemented.

## Prerequisites & Context Gathering

1. Read `AGENTS.md` — especially:
   - `## Universal`: Code Commenting Norms and Semantic Naming Norms.
   - `## Project-Specific`: Tech stack, language-specific casing/naming, source root, build/typecheck command, and module boundary rules.
2. Locate the target OpenSpec change under `openspec/changes/<name>/`. If multiple active changes exist and none was named, ask the user which change to scaffold.
3. Read all available artifacts for the change:
   - `proposal.md`
   - `specs/**/*.md`
   - `design.md`
   - `tasks.md`
   - `review.md` (if `/review` was run)
4. Query **Atlas Live Lens** (`rag_search` across `spec`, `rfc`, `code`, and allowed `atlas` Slices — or `rag_lookup` for structured study references) to align module boundaries, interfaces, and patterns with existing contracts. Verify any `is_potentially_stale: true` `code` hit on disk; if MCP tools are unavailable, inspect `openspec/specs/` and `docs/rfcs/` directly.

## Scaffolding Rules

### 1. New Modules → Real Stubbed Source Files

Create the actual directories and source files in the project's source tree following `AGENTS.md` naming and boundary conventions. Each new file MUST contain:

- **Module / Public API Docstrings:** Clear contract, inputs, outputs, and error behavior.
- **Complete Types, Interfaces & Function/Class Signatures:** Accurate parameter types, return types, and exports so the full architecture is concrete and type-checkable.
- **Imperative Section Comments (No `Step X:` Prefixes):** Inside every non-trivial function/method body, write concise, imperative section comments in execution order (e.g., `// Validate request payload against schema`, `// Check authorization boundary`, `// Persist updated record`).
  - Do **not** prefix comments with repetitive numbering like `Step 1:` or `Step 2:`.
  - Leave a **blank line directly underneath each section comment** so every comment clearly owns the implementation slot immediately below it (preventing `opsx-apply` from accidentally placing code above a comment).
  - **Important:** These section comments are **permanent section markers** — `opsx-apply` will fill in code directly beneath each comment and keep the comments in the final implementation.
- **Unimplemented Placeholder:** End each stubbed function body with the idiomatic unimplemented marker for the project's language (e.g., `throw new Error("TODO: Not implemented")` in TS/JS, `raise NotImplementedError("TODO")` in Python, `todo!()` in Rust).
- **No Premature Implementation:** Do **not** write real business logic during `/scaffold`. Only structural scaffolding, types, signatures, and section comments.

### 2. Existing Source Files → Strict Non-Breaking Policy

Do **not** break compilation or existing tests when scaffolding changes to existing files:

- Prefer documenting exact planned edits (file path, target symbol, signature changes, step-by-step changes) inside `openspec/changes/<name>/scaffold.md`.
- Only touch an existing source file during `/scaffold` if the edit is strictly additive and non-breaking (e.g., adding a new exported type or unused stub method) and keeps existing build/test checks green.

### 3. Architecture Artifact → `openspec/changes/<name>/scaffold.md`

Create `openspec/changes/<name>/scaffold.md` with four mandatory sections:

1. **Phase & Architecture Diagram (Mermaid):**
   - A clear `flowchart` or `sequenceDiagram` showing execution phases, module boundaries, external dependencies, and data flow.
   - Quote labels containing special characters like parentheses or brackets.
2. **File Map:**
   - **New Stubbed Files Created:** Path, responsibility, and key exported symbols.
   - **Planned Edits to Existing Files:** Path, target symbols, and exact step-by-step modifications deferred to `opsx-apply`.
3. **Architectural Decision Justifications:**
   - **Every** architectural decision MUST be explicitly explained and justified:
     - Why the code is split into these specific modules/layers.
     - Why these data structures, interfaces, and design patterns were chosen.
     - Error-handling and boundary strategy.
     - Alternatives considered and why they were rejected.
4. **Traceability:**
   - Map requirements from `specs/` and (if present) `REV-XX` items from `review.md` to the scaffolded modules.

### 4. Verification & Handoff

1. If `AGENTS.md` defines a build/typecheck command, run it (or verify syntax) to confirm the scaffold introduces no broken imports or syntax errors in existing code.
2. Present a concise summary of the created stubs, planned edits, and key architectural decisions, and invite the user to review the architecture before running `/tests` or `opsx-apply`.

## Output Template (`openspec/changes/<name>/scaffold.md`)

```markdown
# Scaffold: <change-name>

- **Date:** YYYY-MM-DD
- **Based On:** `proposal.md`, `specs/`, `design.md` (and `review.md` if present)

## 1. Phase & Architecture Diagram

```mermaid
flowchart TD
    P1["Phase 1: Input Validation"] --> P2["Phase 2: Core Processing"]
    P2 --> P3["Phase 3: Persistence & Response"]
```

## 2. File Map

### New Stubbed Files Created
| File Path | Responsibility | Key Symbols |
| :--- | :--- | :--- |
| `<path>` | `<single-sentence responsibility>` | `<exported types/functions>` |

### Planned Edits to Existing Files (Deferred to `opsx-apply`)
| File Path | Target Symbol(s) | Planned Step-by-Step Changes |
| :--- | :--- | :--- |
| `<path>` | `<symbol>` | `<exact changes to apply>` |

## 3. Architectural Decision Justifications

### AD-01: <Decision Title>
- **Decision:** <What was chosen>
- **Justification:** <Why this fits the requirements, RFCs, and codebase>
- **Alternatives Considered:** <What else was evaluated and why it was not chosen>
- **Trade-offs:** <Known costs or constraints>

## 4. Requirements & Review Traceability

| Source ID / Requirement | Handled By (File / Symbol) | Notes |
| :--- | :--- | :--- |
| `<Spec requirement or REV-XX>` | `<path#symbol>` | `<how it is addressed>` |
```
