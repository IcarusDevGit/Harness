---
name: rag
description: Manage this project's Atlas Live Lens RAG integration — inspect health, bootstrap or re-index local .harness/rag.db, curate central Atlas Slices (agent-guided or via CLI/Web UI), and audit stale Slice rules. Run on demand whenever setting up or maintaining project knowledge retrieval.
---

# Harness `/rag` — Atlas Live Lens Management & Slice Curation

Inspect, bootstrap, re-index, and curate the project's **Atlas Live Lens** RAG (`.harness/rag.yaml` + `.harness/rag.db` + read-only central `atlas.db` Slices) while keeping full CLI parity for manual control.

## Safety & Isolation Invariants

- **Never mutate central `atlas.db`:** Only project-scoped operations (`rag_status`, `rag_index`, `atlas project *`, `atlas tree`) are permitted. Do not run `atlas index`, `atlas mount *`, or `atlas restore` unless the user explicitly asks to administer the central Atlas database.
- **Fail-Closed Slices:** Never add `atlas.include` patterns to `.harness/rag.yaml` without explicit user confirmation.
- **Keep `.harness/rag.db` Gitignored:** Verify `.harness/rag.db*` remains ignored by `.gitignore` and never stage it.

## Mode Selection

Infer the user's intent from their prompt (or default to **1. Health & Bootstrap** when invoked with no arguments):

### 1. Health Check & Bootstrap (`status` / `init`)
1. Check MCP availability first: if `rag_status` is available, call it.
   - If MCP tools are not connected yet (or point to a different project) and the user is in Antigravity, offer/run `python .harness/bind_mcp.py` to automatically bind `~/.gemini/config/mcp_config.json` to the current repository, then run `atlas project status --json` via CLI.
   - If `atlas` is not found on `PATH`, report that clearly and instruct the user to install Atlas globally (e.g., `uv tool install --editable <path-to-atlas>`).
2. Verify `.harness/rag.yaml` exists at the repository root. If missing, run `atlas project init`.
3. Cross-check `local.include` in `.harness/rag.yaml` against `Source Root` in `AGENTS.md` (`## Project-Specific`):
   - If the project uses a source folder other than `src/` (e.g., `app/`, `lib/`, `pkg/`), point this out and ask whether to update `local.include`.
4. Summarize the health report concisely:
   - Local DB presence, document/chunk counts, and any `local_index_missing` warning.
   - Central `atlas.db` presence, active Slice counts, and any `atlas_unavailable` or `atlas_model_mismatch` warnings.
   - If `.harness/rag.db` is missing or empty, offer to run **Re-Index** immediately.

### 2. Re-Index Local Repository (`index` / `sync`)
1. Call `rag_index()` via MCP if connected; otherwise run `atlas project index`.
2. Report `added_count`, `updated_count`, `skipped_count`, `deleted_count`, and any warnings.
3. Recommend running this after `opsx-archive`, after adding/updating RFCs in `docs/rfcs/`, or after major `opsx-apply` edits.

### 3. Curate Central Atlas Slices (`slices`)
1. Show currently configured Slices via `atlas project slice list`.
2. Explore available central mounts/folders read-only via `atlas tree --dirs-only` (or `atlas tree --depth 2`).
3. Offer the user two paths:
   - **Agent-Guided Curation:** Cross-reference `AGENTS.md` (`## Project-Specific`) and `openspec/specs/` against `atlas tree` to propose specific `include` and `exclude` patterns. Wait for explicit user approval, then apply them using:
     - `atlas project slice add <pattern>`
     - `atlas project slice exclude <pattern>`
     - `atlas project slice remove <pattern>`
   - **Manual / Visual Curation:** Tell the user they can launch the local browser picker with `atlas project slice ui` or run the `atlas project slice ...` commands directly.
4. Run `atlas project slice check` after changes to confirm zero stale rules.

### 4. Audit & Verification (`check` / `verify`)
1. Run `atlas project slice check --json` to detect rules matching 0 indexed documents in central `atlas.db`.
2. If the user asks to test retrieval, run `rag_search(query=...)` (or `rag_lookup(...)` for Snipper bundles) and show the returned tiers (`spec` > `rfc` > `change` > `code` > `atlas`), citations, and any staleness or degradation warnings.

## CLI Quick Reference (Always Available Manually)

Include the relevant commands in your summary when helpful so the user can operate the RAG directly from the terminal:

```bash
# Project manifest, MCP bind & local index
atlas project init                 # Create default .harness/rag.yaml
python .harness/bind_mcp.py        # Bind Antigravity global mcp_config.json to this project
atlas project index                # Index local specs, RFCs, changes, and code
atlas project status               # Inspect local & central DB health

# Central Atlas discovery & Slice curation
atlas tree --dirs-only             # Browse available central Mounts & folders
atlas project slice list           # List active atlas.include / atlas.exclude rules
atlas project slice add <path>     # Include a central folder or document
atlas project slice exclude <path> # Exclude a subfolder or document
atlas project slice remove <path>  # Remove an include/exclude rule
atlas project slice check          # Audit rules for 0-match stale patterns
atlas project slice ui             # Open hardened localhost Slice Picker Web UI
```
