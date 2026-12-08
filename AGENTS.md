# AGENTS.md

This repository uses the **Harness** development environment. Every agent working in this repository MUST follow the rules below.

> **Precedence Rule:** `## Project-Specific` overrides `## Universal` whenever there is a conflict.

---

## Universal

### 1. Knowledge Retrieval (RAG-First — Atlas Live Lens)

Harness integrates with **Atlas** (`atlas mcp`, configured via `.harness/rag.yaml` and `.mcp.json`) to merge this repository's local `.harness/rag.db` with read-only Slices of the central `atlas.db`.

1. **Query RAG First:** Before resorting to broad file grepping or making assumptions about architecture, requirements, or reference material:
   - Call **`rag_search(query, limit, tier)`** to retrieve ranked context across local project artifacts and configured Atlas Slices. Use the optional `tier` filter (`spec`, `rfc`, `change`, `code`, or `atlas`) when targeting a specific layer.
   - Call **`rag_lookup(...)`** when searching structured Snipper/study reference bundles within this project's declared `atlas.include` Slices.
2. **Harness Tier Precedence (Authority Order):**
   1. `spec` — `openspec/specs/` (canonical system specifications)
   2. `rfc` — `docs/rfcs/` (accepted architectural and technical decisions)
   3. `change` — `openspec/changes/<active-change>/` (active change artifacts; `archive/` excluded)
   4. `code` — repository source files configured in `.harness/rag.yaml`
   5. `atlas` — external study notes & reference Slices from central `atlas.db` (always subordinate to local specs and RFCs)
3. **Freshness, Warnings & Graceful Fallback:**
   - If a `code` hit returns `is_potentially_stale: true`, read the current file from disk (and/or run `rag_index`) before relying on that snippet.
   - If `rag_search` reports `local_index_missing`, run **`rag_index()`** (or `atlas project index`) to build `.harness/rag.db`.
   - If MCP tools are not connected or `atlas_unavailable` is reported, fall back gracefully to reading `openspec/specs/` and `docs/rfcs/` directly before exploring source files.
4. **Re-Indexing Lifecycle Triggers:** Call **`rag_index()`** (or `atlas project index`) after `opsx-archive` (to index newly synced specs and prune archived changes), after adding or accepting an RFC in `docs/rfcs/`, and after major structural edits in `opsx-apply`.
5. **RAG Management (`/rag` & CLI):** Use the `/rag` skill (or `atlas project ...` CLI commands) to inspect health (`rag_status` / `atlas project status`), curate Atlas Slices (`atlas project slice ...` / `atlas project slice ui`), and audit stale rules.

### 2. RFCs vs. OpenSpec Changes

- **RFCs (`docs/rfcs/`):** Use for enduring, cross-cutting architectural or technical decisions (e.g., database selection, auth architecture, error-handling strategy, deployment topology). Create new RFCs from `docs/rfcs/0000-template.md` using sequential numbering (`0001-short-title.md`).
- **OpenSpec (`openspec/changes/<name>/`):** Use for individual features, enhancements, bug fixes, and scoped changes.

### 3. Spec-Driven Development Workflow

Harness extends standard **OpenSpec** (`opsx-*`) with five companion skills located in `.agents/skills/`:

```text
opsx-explore
  └─► /review (optional)         — critique idea in chat before proposing
        └─► opsx-propose
              ├─► /review (optional)     — critique proposal/specs/design → review.md
              └─► /scaffold (optional)   — stub architecture + section comments → scaffold.md
                    └─► /tests           — test plan matrix + failing TDD tests → tests.md
                          └─► opsx-apply — implement stubs & make all tests pass
                                └─► /walkthrough (optional) — explain what works & how to use/test it
                                      └─► opsx-archive (then rag_index)

On-demand utility: /rag — inspect RAG health, re-index local repo, and curate Atlas Slices
```

#### Workflow Rules & Handoffs

- **`/rag` (On-demand):** Run whenever you want to bootstrap, diagnose, re-index, or curate Atlas Slices for the repository (using MCP tools and/or `atlas` CLI commands).
- **`/review` (Optional):** Run after `opsx-explore` to stress-test an idea, or after `opsx-propose` / `/scaffold` to audit an active change. When an active change exists, findings are written to `openspec/changes/<name>/review.md`.
- **`/scaffold` (Optional, post-`opsx-propose`):** Exposes the full code architecture *before* implementation. Creates real stubbed source files for new modules with plain imperative section comments, keeps existing files non-breaking, and writes `openspec/changes/<name>/scaffold.md` with a Mermaid phase diagram and explicit justifications for every architectural decision.
- **`/tests` (Post-`opsx-propose` or post-`/scaffold`):** Produces both `openspec/changes/<name>/tests.md` (requirements-mapped test matrix) and real executable failing test files (TDD).
- **`opsx-apply` Handoff:**
  - Fill in stubbed function/method bodies created by `/scaffold` while **preserving all section comments permanently** as section markers.
  - Always place each block's implementation **immediately below** its section comment (never above it), separated from the next section comment by a blank line. Before finishing `opsx-apply`, verify that every preserved section comment sits directly above the code block it describes.
  - Follow all planned edits documented in `scaffold.md` for existing files.
  - Do not mark a change complete until all tests defined by `/tests` pass.
- **`/walkthrough` (Optional, post-`opsx-apply`):** Run on demand when you want a concise tour of all working functionalities, copy-pasteable usage examples, and how to test them.
- **Post-`opsx-archive` Handoff:** Run `rag_index()` (or `atlas project index`) so newly synced `openspec/specs/` are indexed and archived changes are pruned from `.harness/rag.db`.

### 4. Code Commenting Norms

1. **Preserve `/scaffold` Section Comments Permanently:** Imperative section comments written during `/scaffold` (e.g., `// Validate input payload`, `# Persist updated session log`) MUST be kept in the final implemented code as living section markers explaining each logical block. Do **not** prefix them with repetitive numbering like `Step 1:` / `Step 2:`. Always place the implementation code **directly below** its corresponding comment (never above it), and only update a section comment if that block's logic intentionally changes.
2. **Public API Docstrings:** Every exported module, class, function, or public interface must include a concise docstring describing its contract, inputs, outputs, and error behavior.
3. **Why, Not Mechanical What:** Outside of section markers, add brief inline comments only for non-obvious invariants, edge cases, performance trade-offs, or external constraints. Do not narrate trivial syntax.

### 5. Semantic Naming Norms (Language-Agnostic)

Apply these semantic principles universally; defer casing and file-naming conventions to `## Project-Specific`:

- **Intention-Revealing Names:** Names must communicate purpose and domain meaning without requiring the reader to inspect the implementation.
- **Domain Vocabulary:** Use the exact terms defined in `openspec/specs/`, `docs/rfcs/`, and the Project-Specific Domain Glossary. Never invent synonyms for the same concept.
- **Boolean Prefixes:** Name boolean variables, fields, and predicates with clear prefixes (`is*`, `has*`, `can*`, `should*`, `did*`).
- **No Opaque Abbreviations or Vague Names:** Avoid `data`, `info`, `temp`, `tmp`, `misc`, `util`, `handle`, `process`, `mgr`, `obj`, `val`, or single-letter names (except short loop indices or well-known math coordinates).
- **Verb-Noun Functions / Noun Types:** Functions and methods start with a precise action verb (`parseInvoice`, `calculateTax`, `fetchUserProfile`); types, classes, and structs are nouns (`InvoiceParser`, `TaxRule`).

### 6. Test Integrity Rule

During `opsx-apply` (and any follow-up refactoring):

1. Every test defined in `openspec/changes/<name>/tests.md` and generated by `/tests` MUST exist and pass before work is considered complete.
2. **Never weaken, skip, comment out, or delete a defined test assertion** to make a suite pass.
3. If a defined test conflicts with a revised requirement or contains a genuine bug, pause and request explicit user approval before modifying the test, and update `tests.md` accordingly.

### 7. Code Language (English-Only)

- **Always write code in English**, regardless of the language used in the user's prompt or conversation.
- This applies to all code artifacts: file/directory names, identifiers (variables, functions, classes, types), section comments, inline comments, docstrings, test descriptions, and technical log/error messages.
- The only exception is explicit user-facing copy or localization resources (`i18n`) intentionally targeting another language.

---

## Project-Specific

> **Template Instructions:** Fill in this section when initializing a new project from Harness. Rules here override `## Universal` on conflict.

### Tech Stack & Commands

- **Language / Runtime:** `<e.g., TypeScript (Node 22) / Python 3.12 / Go 1.23>`
- **Framework / Key Libraries:** `<e.g., Next.js, FastAPI, SQLAlchemy>`
- **Install:** `<e.g., npm install / uv sync>`
- **Build / Typecheck:** `<e.g., npm run typecheck / mypy .>`
- **Test:** `<e.g., npm test / pytest>`
- **Lint / Format:** `<e.g., npm run lint / ruff check .>`

### Language-Specific Naming & Style

- **Files & Directories:** `<e.g., kebab-case.ts / snake_case.py>`
- **Types / Classes:** `<e.g., PascalCase>`
- **Functions & Variables:** `<e.g., camelCase / snake_case>`
- **Constants:** `<e.g., UPPER_SNAKE_CASE>`
- **Test File Convention:** `<e.g., *.test.ts colocated / tests/test_*.py>`

### Domain Glossary

| Term | Definition |
| :--- | :--- |
| `<Term>` | `<Canonical meaning in this project>` |

### Architecture & Module Boundaries

- **Source Root:** `<e.g., src/>`
- **Test Root:** `<e.g., tests/>`
- **Boundary Rules:** `<e.g., domain/ must not import from infra/ or ui/>`

### Project Overrides

- `<List any intentional overrides to ## Universal here, or write "None.">"
