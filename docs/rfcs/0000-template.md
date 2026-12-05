# RFC-0000: <Short Descriptive Title>

- **Status:** Draft | Proposed | Accepted | Superseded by RFC-XXXX | Rejected
- **Date:** YYYY-MM-DD
- **Authors:** <Name(s)>
- **Related Specs / RFCs:** <Links to `openspec/specs/` or other `docs/rfcs/` files>

> **Scope Reminder:** RFCs capture enduring, cross-cutting architectural or technical decisions (e.g., data storage, authentication, API conventions, deployment). For individual features or scoped changes, use OpenSpec (`openspec/changes/<name>/`).

---

## 1. Context & Problem Statement

Describe the technical or architectural problem, constraints, and why a project-wide decision is needed now.

## 2. Goals & Non-Goals

### Goals
- <What this decision must achieve>

### Non-Goals
- <What is explicitly out of scope>

## 3. Proposed Decision

Clearly state the chosen architecture, technology, or convention. Include a Mermaid diagram when illustrating system boundaries, data flow, or component interactions.

```mermaid
flowchart LR
    A["Component A"] --> B["Component B"]
```

## 4. Alternatives Considered

| Alternative | Pros | Cons | Why Not Chosen |
| :--- | :--- | :--- | :--- |
| `<Option A>` | `<Pros>` | `<Cons>` | `<Reason>` |
| `<Option B>` | `<Pros>` | `<Cons>` | `<Reason>` |

## 5. Consequences & Trade-Offs

- **Positive:** <Expected benefits>
- **Negative / Costs:** <Complexity, migration effort, lock-in, operational overhead>
- **Risks & Mitigations:** <Known risks and how we mitigate them>

## 6. Impact on Existing Specs & Conventions

- Updates required in `AGENTS.md` (`## Project-Specific`): <Yes/No — details>
- Affected `openspec/specs/` domains: <List or "None">
- Migration / Rollout plan: <Steps if applicable>
