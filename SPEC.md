# Harness — Specification

> **Status:** Draft v1 (Generated from discovery interview)  
> **Source Notes:** [brainstorm.md](./brainstorm.md)

---

## 1. Overview & Deliverable

**Harness** is a **project template / starter repository** that developers clone or copy into each new project. It establishes an agent-agnostic AI-assisted development environment with:

1. A structured `AGENTS.md` defining universal conventions and project-specific overrides.
2. An RFC workflow (`docs/rfcs/`) for cross-cutting architectural and technical decisions.
3. Companion Spec-Driven Development skills (`/review`, `/scaffold`, `/tests`) that plug cleanly into **OpenSpec** without forking it.
4. A **Local RAG** knowledge layer (detailed design deferred to Phase 2) prioritized by agents for context retrieval, with specs ranked highest.

### Target Agent Layout (Agent-Agnostic Standard)

```text
<project-root>/
├── AGENTS.md                        # Root instructions (## Universal + ## Project-Specific)
├── docs/
│   └── rfcs/                        # Cross-cutting architectural & technical RFCs
│       └── 0000-template.md
├── openspec/                        # Managed by OpenSpec (specs/ + changes/<name>/)
├── .agents/
│   └── skills/
│       ├── review/SKILL.md          # /review companion skill
│       ├── scaffold/SKILL.md        # /scaffold companion skill
│       └── tests/SKILL.md           # /tests companion skill
└── .harness/                        # Local tooling & RAG storage (Phase 2, rag.db gitignored)
```

---

## 2. Harness Development Environment (`AGENTS.md` & RFCs)

### 2.1 `AGENTS.md` Structure

A single root `AGENTS.md` divided into two top-level sections:

1. **`## Universal`** — Shared engineering and agent behavior norms across all Harness projects:
   - **RAG-First Retrieval:** Prioritize querying the local RAG over ad-hoc file grepping or assumptions, with OpenSpec specs and RFCs prioritized over external docs.
   - **Spec-Driven Workflow Glue:** Directs agents on when and how to use OpenSpec (`opsx-explore`, `opsx-propose`, `opsx-apply`, `opsx-archive`) alongside the Harness companion skills (`/review`, `/scaffold`, `/tests`).
   - **Code Commenting Norms:**
     - Step-by-step comments written during `/scaffold` are **kept permanently** in the implemented code as section markers explaining each logical step.
     - Public APIs/modules carry concise docstrings; non-obvious invariants or trade-offs include brief `why` comments.
   - **Semantic Naming Norms (Language-Agnostic):**
     - Intention-revealing names aligned with the project's domain vocabulary.
     - Clear boolean prefixes (`is*`, `has*`, `can*`, `should*`).
     - Avoid opaque abbreviations and generic names (`data`, `temp`, `handle`, `misc`).
   - **Test Integrity Rule:** During `opsx-apply`, all tests defined by `/tests` must pass before marking work complete. Agents must not weaken or delete defined assertions without explicit user approval.

2. **`## Project-Specific`** — Populated per cloned project; overrides `## Universal` on conflict:
   - Tech stack, runtime, build/test commands.
   - Language-specific casing and style conventions (e.g., `camelCase` vs `snake_case`, file naming).
   - Domain glossary, module boundaries, and project constraints.

### 2.2 RFCs (`docs/rfcs/`)

- **Purpose:** Record cross-cutting, project-wide architectural or technical decisions (e.g., database choice, authentication model, deployment topology).
- **Boundary with OpenSpec:**
  - **RFCs** = enduring, cross-cutting architectural/technical decisions.
  - **OpenSpec (`openspec/changes/<name>/`)** = individual features, enhancements, and scoped changes.
- **RAG Indexing:** All accepted RFCs in `docs/rfcs/` are indexed by the Local RAG alongside `openspec/specs/`.

---

## 3. Spec-Driven Skill Suite (OpenSpec Integration)

### 3.1 Integration Strategy

- Harness provides **companion skills** under `.agents/skills/` that operate on standard OpenSpec directories (`openspec/changes/<name>/`) **without forking or modifying OpenSpec**.
- `AGENTS.md` defines the end-to-end workflow sequence and gates.

### 3.2 End-to-End Workflow

```mermaid
flowchart LR
    Explore["opsx-explore"] --> Review["/review (optional)"]
    Review --> Propose["opsx-propose"]
    Explore --> Propose
    Propose --> Review2["/review (optional)"]
    Propose --> Scaffold["/scaffold (optional)"]
    Review2 --> Scaffold
    Scaffold --> Tests["/tests"]
    Propose --> Tests
    Tests --> Apply["opsx-apply"]
    Apply --> Archive["opsx-archive"]
```

### 3.3 Phase 1: `/review` (Optional)

- **When to run:** Flexible — either immediately after `opsx-explore` (critiquing the proposed idea in chat before creating change artifacts) OR after `opsx-propose` / `/scaffold` (critiquing an active OpenSpec change).
- **Inputs:** Current exploration context, or `openspec/changes/<name>/{proposal.md, specs/, design.md, scaffold.md}`.
- **Output:**
  - Structured analysis grouped into:
    1. **Edge Cases**
    2. **Vulnerabilities & Security Risks**
    3. **Architectural / Design Problems**
    4. **Concrete Suggestions**
  - When run against an existing OpenSpec change, persists findings to `openspec/changes/<name>/review.md`.

### 3.4 Phase 2: `/scaffold` (Optional, Post-`opsx-propose`)

- **Problem Solved:** Exposes the full code architecture for human review *before* implementation begins.
- **Hybrid Output:**
  1. **Real Stubbed Source Files (New Modules):**
     - Creates the actual directory structure, module/class/function signatures, types/interfaces, and **step-by-step section comments** inside function bodies, with `TODO` / unimplemented placeholders.
  2. **Existing Source Files (Non-Breaking Policy):**
     - For files that already exist, adds only non-breaking stubs/signatures OR documents the exact planned edits in `scaffold.md` so the repository continues to compile and pass existing tests.
  3. **Architecture Artifact (`openspec/changes/<name>/scaffold.md`):**
     - **Phase / Architecture Diagram** (Mermaid) showing module boundaries, data flow, and execution phases.
     - **File Map** listing new stubbed files and planned edits to existing files.
     - **Architectural Decision Justifications:** Every structural decision (module split, patterns, data structures, interfaces, error boundaries) must be explicitly justified and explained by the agent.
- **Handoff to `opsx-apply`:** During implementation, the agent fills in the stub bodies while **preserving the step-by-step comments permanently** as section markers.

### 3.5 Phase 3: `/tests` (Post-Proposal or Post-Scaffold)

- **When to run:** Standalone skill run after `/scaffold` (or directly after `opsx-propose` if `/scaffold` was skipped).
- **Output (TDD Dual Deliverable):**
  1. **Test Plan Matrix (`openspec/changes/<name>/tests.md`):** Lists all required unit, integration, and edge-case tests mapped directly to OpenSpec requirements and `/review` findings.
  2. **Executable Failing Test Files:** Creates real test files in the project's test suite that fail against the current stubs/codebase and define the approval criteria for `opsx-apply`.

---

## 5. Implementation Roadmap

1. **Phase 1 — Core Template & Spec-Driven Skills:**
   - Author root `AGENTS.md` (`## Universal` + `## Project-Specific` template).
   - Create `docs/rfcs/0000-template.md`.
   - Build `.agents/skills/review/SKILL.md`, `.agents/skills/scaffold/SKILL.md`, and `.agents/skills/tests/SKILL.md`.