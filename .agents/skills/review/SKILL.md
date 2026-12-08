---
name: review
description: Stress-test an explored idea or an active OpenSpec change for edge cases, security vulnerabilities, architectural problems, and concrete improvements. Use optionally after opsx-explore (conversational critique) or after opsx-propose / /scaffold (persisted to openspec/changes/<name>/review.md).
---

# Harness `/review` — Adversarial Design & Spec Review

Critically evaluate a proposed idea or active OpenSpec change **before implementation** to surface blind spots, edge cases, security risks, and architectural flaws.

## Prerequisites & Context Gathering

1. Check `AGENTS.md` (especially `## Project-Specific`) for domain constraints, stack details, and module boundaries.
2. Query **Atlas Live Lens** first when MCP tools are connected:
   - Call `rag_search` (targeting `tier="spec"`, `tier="rfc"`, and optionally `tier="atlas"` for reference architecture/security notes) and `rag_lookup` if relevant Snipper Slices are enabled.
   - Remember that local `spec` and `rfc` hits always take precedence over external `atlas` notes, and verify any `is_potentially_stale: true` `code` hit directly on disk.
   - If MCP tools are unavailable or return `atlas_unavailable`, scan `openspec/specs/` and `docs/rfcs/` directly.
3. Determine which review mode applies:
   - **Mode A — Pre-Proposal (Post-`opsx-explore`):** No target OpenSpec change directory exists yet, or the user asks to review the idea currently being explored in chat.
   - **Mode B — Active Change (Post-`opsx-propose` or Post-`/scaffold`):** An OpenSpec change exists at `openspec/changes/<name>/`. Read all present artifacts:
     - `proposal.md`
     - `specs/**/*.md`
     - `design.md`
     - `tasks.md`
     - `scaffold.md` (if `/scaffold` has been run) and any referenced stubbed files.
   - If multiple active changes exist under `openspec/changes/` and the user did not specify one, ask which change to review.

## Review Procedure

Analyze the idea or change systematically across four mandatory lenses. Ground every finding in concrete scenarios, requirements, or code/spec references — avoid generic filler.

### 1. Edge Cases
- Boundary values, empty/null/huge inputs, unicode/encoding, timezone/clock skew.
- Concurrency, race conditions, idempotency, retries, partial failures, out-of-order events.
- State transitions, backwards compatibility, migrations, and rollback behavior.

### 2. Vulnerabilities & Security Risks
- Input validation, injection (SQL, command, template, path traversal, XSS/SSRF).
- Authentication, authorization, privilege escalation, tenant isolation, IDOR.
- Secrets handling, sensitive data leakage in logs/errors, rate limiting, DoS vectors.
- Supply chain or unsafe defaults.

### 3. Architectural & Design Problems
- Conflicts with existing `openspec/specs/`, `docs/rfcs/`, or `AGENTS.md` module boundaries.
- Tight coupling, leaky abstractions, missing error boundaries, unclear ownership.
- Over-engineering, hidden performance bottlenecks, scalability cliffs, or untestable designs.
- Gaps or contradictions between `proposal.md`, `specs/`, `design.md`, and `scaffold.md`.

### 4. Concrete Suggestions
- Actionable, prioritized recommendations tied to the findings above.
- Simpler alternatives where applicable.
- Specific questions that should be resolved with the user before proceeding to `opsx-propose`, `/scaffold`, `/tests`, or `opsx-apply`.

## Output Rules

- **Severity Tags:** Tag every finding in Sections 1–3 with `[Critical]`, `[High]`, `[Medium]`, or `[Low]`.
- **Unique IDs:** Assign stable IDs (`REV-01`, `REV-02`, ...) so `/scaffold` and `/tests` can trace directly back to review findings.
- **Mode A (Pre-Proposal):** Present the structured review directly in chat. Do **not** create files unless the user explicitly asks to save it.
- **Mode B (Active Change):**
  1. Write the full review to `openspec/changes/<name>/review.md` using the template below.
  2. Present a concise summary in chat highlighting any `[Critical]` or `[High]` blockers and recommended next steps.
- **Strict Read-Only on Source Code:** `/review` MUST NOT modify application source files or silently alter `proposal.md`/`specs/`.

## Output Template (`openspec/changes/<name>/review.md`)

```markdown
# Review: <change-name>

- **Date:** YYYY-MM-DD
- **Reviewed Artifacts:** <list of files reviewed>
- **Verdict:** Ready to Proceed | Proceed with Minor Fixes | Needs Revision Before Proceeding

## 1. Edge Cases

- **[REV-01] [Severity] <Title>**
  - **Scenario:** <Exact trigger / condition>
  - **Impact:** <What breaks or behaves unexpectedly>
  - **Mitigation:** <Recommended handling>

## 2. Vulnerabilities & Security Risks

- **[REV-02] [Severity] <Title>**
  - **Vector:** <How it can be exploited or triggered>
  - **Impact:** <Security or data consequence>
  - **Mitigation:** <Concrete control>

## 3. Architectural & Design Problems

- **[REV-03] [Severity] <Title>**
  - **Location / Reference:** <Spec, RFC, design section, or stubbed module>
  - **Problem:** <Why this causes friction, conflict, or fragility>
  - **Recommendation:** <Better structural approach>

## 4. Concrete Suggestions & Open Questions

- <Actionable improvement or decision needed from the user>
```
