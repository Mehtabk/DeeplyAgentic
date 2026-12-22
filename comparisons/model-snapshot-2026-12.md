# Platform Snapshot — Dec 2026

> ⚠ **Dated snapshot, not a leaderboard.** Snapshot date: **2026-12-22**. It covers
> protocols, frameworks and agent platforms, each with one source. It deliberately
> names **no frontier model versions**: they were not verified for this update and
> they age within weeks. Superseded by whatever you read next; check the source link
> before you decide.

Companion to [`model-snapshot-2026-10.md`](./model-snapshot-2026-10.md). That file's model
names are unsourced and stay as a point-in-time record.

---

## Protocols and standards

| Item | State on 2026-12-22 | Source |
|------|--------------------|--------|
| MCP | Current spec revision is 2026-07-28: stateless core (no `initialize` handshake), Tasks moved to an extension, Dynamic Client Registration deprecated in favour of Client ID Metadata Documents | [MCP changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| A2A | v1.0.0 released 2026-03-12 (Signed Agent Cards, multi-tenancy); v1.0.1 on 2026-05-28 | [a2aproject/A2A releases](https://github.com/a2aproject/A2A/releases) |
| NIST | AI Agent Standards Initiative launched 2026-02-17; page updated 2026-11-09 | [NIST CAISI](https://www.nist.gov/caisi/ai-agent-standards-initiative) |
| OpenTelemetry GenAI conventions | Moved to their own repository; the `gen_ai.*` conventions are still in "Development" status per a secondary source dated 2026-12-03 | [semantic-conventions-genai](https://github.com/open-telemetry/semantic-conventions-genai) |

## Frameworks

| Framework | State on 2026-12-22 | Source |
|-----------|--------------------|--------|
| AutoGen | Archived: no bug fixes, security fixes or new features; README points to Microsoft Agent Framework | [microsoft/autogen](https://github.com/microsoft/autogen) |
| Microsoft Agent Framework | Latest Python release python-1.29.0 on 2026-12-18 | [releases](https://github.com/microsoft/agent-framework/releases) |
| LangGraph | Latest release 1.3.5 on 2026-12-18 | [releases](https://github.com/langchain-ai/langgraph/releases) |
| CrewAI | Latest release 1.15.54 on 2026-12-19 | [releases](https://github.com/crewAIInc/crewAI/releases) |
| OpenAI Agents SDK | Stable line v0.29.0 (2026-12-21); a v1.0.0-alpha line is in progress, so there is no 1.0 GA yet | [releases](https://github.com/openai/openai-agents-python/releases) |
| Mastra | `@mastra/core` 1.91.0 on 2026-12-18 | [mastra-ai/mastra](https://github.com/mastra-ai/mastra) |
| Strands Agents | Repository moved to `strands-agents/harness-sdk`; Python v1.70.0 | [strands-agents/harness-sdk](https://github.com/strands-agents/harness-sdk) |
| Deep Agents (LangChain) | Actively released | [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) |

## Platform direction (vendor announcements, previews, vendor claims)

| Item | State | Source |
|------|-------|--------|
| AWS re:Invent 2026 | Agent fleet governance and cost controls announced, mostly in preview or gated preview (agent registry, policy enforced outside agent code, cheaper built-in evaluations) | [AWS recap](https://aws.amazon.com/blogs/machine-learning/reinvent-2026-recap-control-ai-costs-and-govern-agent-fleets-with-amazon-bedrock-agentcore-and-strands/) |
| OpenSearch 3.10 | Hybrid fusion mode without a search pipeline; Agent Traces in Dashboards (2026-11-19) | [OpenSearch blog](https://opensearch.org/blog/explore-opensearch-3-10/) |

---

## The rule that outlives the table

Protocols and frameworks are moving faster than review cycles. Keep model IDs, tool
protocols and framework choice behind interfaces and config. Re-check the source link of
any row before relying on it.
