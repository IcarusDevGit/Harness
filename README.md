# Harness

**Harness** is an agent-agnostic starter template for spec-driven, RAG-assisted software development. It combines:

- **[AGENTS.md](./AGENTS.md)** — Universal engineering norms (`## Universal`) and per-project overrides (`## Project-Specific`).
- **RFCs (`docs/rfcs/`)** — Enduring, cross-cutting architectural decisions using [0000-template.md](./docs/rfcs/0000-template.md).
- **OpenSpec Companion Skills (`.agents/skills/`)** — `/review`, `/scaffold`, `/tests`, `/walkthrough`, and `/rag`, designed to plug into standard OpenSpec (`opsx-*`) without forking it.
- **Atlas Live Lens RAG (`.harness/rag.yaml` + `.mcp.json`)** — Local hybrid RAG (`.harness/rag.db`, gitignored) merged with strictly read-only Slices of a central **Atlas** knowledge database (`atlas.db`).

---

## Quick Start (New Project)

### 1. Clone Harness & Detach Origin

```powershell
git clone https://github.com/IcarusDevGit/Harness.git MyProject
cd MyProject
git remote rename origin harness
```

### 2. Initialize OpenSpec

```powershell
openspec init
```

### 3. Configure `AGENTS.md`

Fill in `## Project-Specific` in [AGENTS.md](./AGENTS.md) (tech stack, commands, naming style, domain glossary, and module boundaries). If your source code lives outside `src/` (e.g., `app/`, `lib/`), update `local.include` in [.harness/rag.yaml](./.harness/rag.yaml) to match.

---

## Setting Up Atlas Live Lens RAG

Harness delegates all local indexing, hybrid search, and central `atlas.db` Slice isolation to the **Atlas** CLI/MCP engine.

### 1. Install `atlas` Globally on `PATH` (One-Time per Machine)

```powershell
uv tool install --editable C:\Dev\Atlas
atlas status
```

### 2. Index the Local Repository & Curate Atlas Slices

You can run the `/rag` agent skill inside your project, or manage everything directly from the CLI:

```powershell
# Index local specs, RFCs, active changes, and source code into .harness/rag.db
atlas project index

# Inspect local + central DB health
atlas project status

# Browse available central Atlas Mounts and folders (read-only)
atlas tree --dirs-only

# Curate central Atlas Slices via CLI or the local browser picker
atlas project slice add notes/backend/
atlas project slice exclude notes/backend/legacy/
atlas project slice ui

# Audit active rules for stale/0-match patterns
atlas project slice check
```

### 3. MCP Server Configuration

- **Agent-agnostic / per-repo MCP hosts (Claude Code, Cursor, etc.):** [.mcp.json](./.mcp.json) is already included at the repo root and launches `atlas mcp` using the repository as the working directory.
- **Global MCP hosts (Antigravity `~/.gemini/config/mcp_config.json`):** Run the included helper from the project root to point `atlas-live-lens` at your new project automatically (no manual JSON editing needed):

```powershell
python .harness/bind_mcp.py
```

*(Then reload MCP servers in the IDE if it is already open.)*

> **Note:** Keep `.harness/rag.yaml` committed (it is portable and fail-closed with `atlas.include: []` by default) and keep `.harness/rag.db*` gitignored.

---

## Spec-Driven Workflow

```text
opsx-explore
  └─► /review (optional)
        └─► opsx-propose
              ├─► /review (optional)
              └─► /scaffold (optional)
                    └─► /tests
                          └─► opsx-apply
                                └─► /walkthrough (optional)
                                      └─► opsx-archive → rag_index
```

Use `/rag` on demand anytime to check index health, re-index after archiving changes, or adjust central Atlas Slices.
