---
name: walkthrough
description: Explain all working functionalities after opsx-apply (or for the current project) with concrete usage examples and how to run automated and manual tests. Run optionally on demand to avoid unnecessary token spend.
---

# Harness `/walkthrough` — Post-Apply Usage & Testing Guide

Give the user a concise, human-friendly tour of what is currently working, how to invoke/use it, and how to test it — strictly grounded in the real implemented code.

## Prerequisites & Context Gathering

1. Read `AGENTS.md` (`## Project-Specific`) for the project's runtime, install, run, and test commands.
2. Determine the scope:
   - **Active OpenSpec Change (default):** Locate the active change under `openspec/changes/<name>/`. Read `proposal.md`, `specs/**/*.md`, `tasks.md`, and `tests.md` (if present). If multiple active changes exist and the user didn't name one, ask which change to walk through.
   - **General Project Scope:** If no active change exists (or the user asks for the whole project), inspect the project's entry points (`pyproject.toml`, `package.json`, CLI/API entry files) and `openspec/specs/`.
3. Inspect the **actual implemented source files** (CLI flags, API routes, function signatures, config/file paths) and test files before writing any examples. **Never invent or guess commands, flags, endpoints, or outputs.**

## Walkthrough Rules

- **Token-Conscious & Practical:** Keep explanations crisp and scannable. Focus on what a human needs to understand, run, and verify the feature right now — avoid repeating full spec text or dumping raw source files.
- **Copy-Pasteable Examples:** Every command, request, or code snippet must be directly runnable in the user's environment and match the exact implemented interface.
- **Read-Only by Default:** Output the walkthrough directly in chat. Do **not** create or modify files (such as `README.md`) unless the user explicitly asks you to.

## Output Structure

Present the walkthrough in chat using these sections:

### 1. What's Working
- Bullet list of every implemented capability and key behavior (including important error/edge-case handling).

### 2. How to Use It
- Prerequisites if any (e.g., install command, env vars, where local files are stored).
- Concrete, copy-pasteable usage examples covering the main workflows (CLI commands, HTTP requests, or Python/TS usage snippets) with a brief note on what each example does.

### 3. How to Test It
- **Automated Tests:** Exact command to run the full test suite and (when helpful) the targeted test file(s) for this change.
- **Quick Manual Smoke Test:** 1–3 short end-to-end steps the user can run right now, stating the exact expected output or side effect for each step.

### 4. Notes & Limitations *(omit if none)*
- Any intentionally deferred items, known edge-case caveats, or cleanup tips (e.g., where temporary data files are written).
- If the change introduced or modified specs, RFCs, or major source modules, remind the user (or offer) to run `rag_index` / `atlas project index` after `opsx-archive` to keep `.harness/rag.db` fresh.
