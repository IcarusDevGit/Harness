---
name: tests
description: Define all required tests for an OpenSpec change to be approved. Produces BOTH a requirements-mapped test plan matrix (openspec/changes/<name>/tests.md) AND real executable failing test files (TDD) ready to turn green during opsx-apply. Run after /scaffold or directly after opsx-propose.
---

# Harness `/tests` — Test Definition & TDD Gate

Define the complete verification contract for an active OpenSpec change **before implementation** by producing a traceable test plan matrix and executable failing tests.

## Prerequisites & Context Gathering

1. Read `AGENTS.md` — especially:
   - `## Universal`: Test Integrity Rule and Semantic Naming Norms.
   - `## Project-Specific`: Test command, test root, test file convention, and tech stack.
2. Locate the target OpenSpec change under `openspec/changes/<name>/`. If multiple active changes exist and none was named, ask the user which change to define tests for.
3. Read all available artifacts for the change:
   - `proposal.md`
   - `specs/**/*.md` (primary source of functional & non-functional requirements)
   - `design.md`
   - `review.md` (if present — mine `[Critical]` and `[High]` edge cases and security findings)
   - `scaffold.md` and stubbed source files (if `/scaffold` was run — use exact exported types and signatures)
4. Query **Atlas Live Lens** (`rag_search` with `tier="spec"` and `tier="rfc"`) when MCP tools are available to check cross-cutting invariants, error contracts, and non-functional requirements that new tests must preserve. Fall back to reading `openspec/specs/` and `docs/rfcs/` directly if MCP is not connected.

## Test Definition Procedure

### 1. Design Complete Test Coverage

Derive concrete test cases covering:

- **Happy Path / Core Requirements:** Every requirement and scenario in `specs/**/*.md` MUST have at least one mapped test case.
- **Edge Cases & Boundaries:** Empty/null/max inputs, invalid formats, state transitions, idempotency, retries, and every applicable `REV-XX` item from `review.md`.
- **Error & Security Paths:** Unauthorized access, invalid inputs, dependency failures, and expected error types/codes.
- **Integration / Contract Tests:** End-to-end boundaries between modules or external adapters where applicable.

Assign each test case a unique ID (`TC-01`, `TC-02`, ...).

### 2. Write the Test Plan Matrix (`openspec/changes/<name>/tests.md`)

Create `openspec/changes/<name>/tests.md` mapping every `TC-XX` to its requirement/review source, test level, test file path, setup/input, and expected assertion.

### 3. Write Real Executable Failing Test Files (TDD)

Create real test files in the project's test suite following `AGENTS.md` conventions:

- **Exact Signatures:** Import from the stubbed modules created by `/scaffold` (or target the agreed public interface from `design.md` if `/scaffold` was skipped).
- **Real Assertions:** Assert the actual expected outputs, state changes, and error behaviors — never write empty `expect(true).toBe(true)` placeholders.
- **Traceable Test Names:** Reference the `TC-XX` ID in each test description (e.g., `TC-01: rejects expired auth token`).
- **No Production Logic:** Do **not** implement the production code under test during `/tests`.

### 4. Verify TDD Red State

If a test command is configured in `AGENTS.md` (`## Project-Specific`):

1. Run the new test files to verify they are discovered and **fail for the right reason** (unimplemented stub / missing behavior — **not** syntax errors or broken test harness setup).
2. Confirm existing unrelated tests in the repository still pass.
3. Report the test plan summary, created test files, and red-state verification output to the user.

> **Handoff to `opsx-apply`:** Under the Test Integrity Rule in `AGENTS.md`, `opsx-apply` MUST make every `TC-XX` test pass without weakening, skipping, or deleting assertions unless explicitly approved by the user.

## Output Template (`openspec/changes/<name>/tests.md`)

```markdown
# Test Plan: <change-name>

- **Date:** YYYY-MM-DD
- **Derived From:** `specs/`, `design.md` (and `review.md`, `scaffold.md` if present)
- **Test Command:** `<command from AGENTS.md>`

## Approval Criteria

This change is approved for `opsx-archive` only when:
1. All test cases (`TC-01` through `TC-NN`) below are implemented and passing.
2. All pre-existing repository tests remain passing.
3. No assertions in the generated test files have been weakened or skipped without explicit user approval.

## Test Matrix

| Test ID | Source (Spec / `REV-XX`) | Level | Test File | Scenario & Expected Outcome |
| :--- | :--- | :--- | :--- | :--- |
| `TC-01` | `<Spec Req / REV-01>` | Unit | `<path/to/test>` | `<Input/condition → exact expected result>` |
| `TC-02` | `<Spec Req>` | Integration | `<path/to/test>` | `<Input/condition → exact expected result>` |

## Notes & Test Fixtures

- <Shared fixtures, mocks, or test environment prerequisites>
```
