# Agent Architecture Decision Records

> Document your agent system design decisions. Like ADRs, but for AI agents.

When building agent systems, you make dozens of architectural decisions:
- Which tasks get their own agent vs. stay in one?
- When should an agent escalate vs. retry?
- How much autonomy does each agent get?

Document them here so your team (and future you) understands why.

---

## Template

Use this template for each decision:

```markdown
# ADR-[NUMBER]: [Title]

## Status
[Proposed | Accepted | Deprecated | Superseded]

## Context
What is the situation that requires a decision?

## Decision
What did we decide?

## Consequences
What are the trade-offs?

## Alternatives Considered
What else did we evaluate?
```

---

## Example Decisions

| # | Decision | Status |
|---|----------|--------|
| 1 | [Separate Planner and Executor agents](./001-separate-planner-executor.md) | Accepted |
| 2 | [Use MCP for all tool connections](./002-mcp-for-tools.md) | Accepted |
| 3 | [Validator runs before every user-facing output](./003-validator-before-output.md) | Accepted |
| 4 | [Why Claude Fable 5 for long-running tasks](./004-fable5-for-long-running-tasks.md) | Accepted (June 2026, model names are point-in-time) |
| 5 | [Deploy agents with pipeline-bound identity, not runner-held keys](./005-keyless-deploy-pipeline-identity.md) | Accepted |
| 6 | [Grounding is a tool-design choice; safety is a gate, not a prompt](./006-grounding-is-tool-design-safety-is-a-gate.md) | Accepted |
| 7 | [Retrieval quality is measured, not scored](./007-retrieval-quality-is-measured-not-scored.md) | Accepted (Dec 2026) |

---

## When to Write an ADR

- Adding a new agent to the system
- Changing how agents communicate
- Modifying escalation or retry logic
- Choosing between frameworks or protocols
- Setting autonomy boundaries
