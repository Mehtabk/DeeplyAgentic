# The Agentic Stack

> A curated guide to building production-grade AI agent systems — organized by architecture layer.

Most agent projects fail not because of bad models, but because of missing architecture. This repo maps the tools, frameworks, and patterns you need at each layer of the stack.

## The 4-Layer Architecture

```
┌─────────────────────────────────────────┐
│  🎯  Orchestration Layer            │
├─────────────────────────────────────────┤
│  🧠  Agent Layer (Skills + Memory)  │
├─────────────────────────────────────────┤
│  🔌  Tool Layer (MCP + APIs)        │
├─────────────────────────────────────────┤
│  🛡️  Guardrails Layer              │
└─────────────────────────────────────────┘
```

---

## Layer 4: Orchestration

Routes requests to the right agent. Coordinates multi-agent workflows. Governs outputs.

| Tool | Description | Link |
|------|-------------|------|
| Agent Squad | Multi-agent orchestration framework (originally from AWS Labs, now maintained as 2FastLabs/agent-squad) | [GitHub](https://github.com/2FastLabs/agent-squad) |
| OpenAI Swarm | Lightweight multi-agent patterns (educational; see the OpenAI Agents SDK for production) | [GitHub](https://github.com/openai/swarm) |
| Claude Flow | Multi-agent orchestration for Claude | [GitHub](https://github.com/ruvnet/ruflo) |
| Microsoft Copilot Studio | Enterprise multi-agent orchestration | [Docs](https://www.microsoft.com/en-us/microsoft-copilot/blog/copilot-studio/) |
| LangGraph | Stateful agent workflows | [GitHub](https://github.com/langchain-ai/langgraph) |
| CrewAI | Role-based multi-agent framework | [GitHub](https://github.com/crewAIInc/crewAI) |
| AutoGen *(archived)* | Multi-agent conversation framework. Its README says it is archived with no bug fixes, security fixes or new features, and points to Microsoft Agent Framework. Not for new builds. | [GitHub](https://github.com/microsoft/autogen) |
| Microsoft Agent Framework | AutoGen's successor from Microsoft | [GitHub](https://github.com/microsoft/agent-framework) |

## Layer 3: Agents (Skills + Memory)

Individual agents with domain expertise, memory, and reasoning capabilities.

| Tool | Description | Link |
|------|-------------|------|
| Claude Code | Agentic coding in terminal | [Docs](https://code.claude.com/docs/en/overview) |
| Frontier models | Model names age within weeks, so none are listed here. Treat the model as a config value. | [Dated platform snapshot](../comparisons/model-snapshot-2026-12.md) |
| OpenAI Agents SDK | Build agents with tools and handoffs | [GitHub](https://github.com/openai/openai-agents-python) |
| Agno | Lightweight, high-performance agents | [GitHub](https://github.com/agno-agi/agno) |
| Mastra | TypeScript agent framework | [GitHub](https://github.com/mastra-ai/mastra) |
| Semantic Anchors | Shared vocabulary for LLM agents | [GitHub](https://github.com/LLM-Coding/Semantic-Anchors) |
| Second-Me | Build your AI clone — trains on your memories, runs fully offline | [GitHub](https://github.com/mindverse/Second-Me) |
| Skills.sh | Open ecosystem for reusable agent skills — install procedural knowledge with one command across 20+ agents | [Website](https://www.skills.sh) |

## Layer 2: Tools (MCP + APIs)

Connect agents to external systems via standardized protocols.

| Tool | Description | Link |
|------|-------------|------|
| MCP Specification | Model Context Protocol standard | [Docs](https://modelcontextprotocol.io/) |
| Awesome MCP Servers | Collection of MCP servers | [GitHub](https://github.com/punkpeye/awesome-mcp-servers) |
| MCP Agent | Build agents using MCP workflows | [GitHub](https://github.com/lastmile-ai/mcp-agent) |
| Composio | 250+ tool integrations for agents | [GitHub](https://github.com/ComposioHQ/composio) |
| CodeGraph | MCP server that pre-indexes codebases into a knowledge graph. README claims 88% fewer tool calls (vendor benchmark) | [GitHub](https://github.com/colbymchenry/codegraph) |
| Transformer Explainer | Interactive GPT-2 visualization in browser — understand what's inside | [GitHub](https://github.com/poloclub/transformer-explainer) |

## Layer 1: Guardrails

Hard constraints, quality hooks, and human-in-the-loop escalation.

| Tool | Description | Link |
|------|-------------|------|
| Guardrails AI | Input/output validation for LLMs | [GitHub](https://github.com/guardrails-ai/guardrails) |
| NeMo Guardrails | NVIDIA's programmable guardrails | [GitHub](https://github.com/NVIDIA-NeMo/Guardrails) |
| LLM Guard | Security toolkit for LLM interactions | [GitHub](https://github.com/protectai/llm-guard) |
| BullshitBench | Benchmark testing if LLMs challenge nonsensical prompts instead of confidently answering | [GitHub](https://github.com/petergpt/bullshit-benchmark) |

---

## Key Stats (Dec 2026)

Same figures and sources as the [main README](../README.md#key-stats-dec-2026). The May 2026 figures (80% of apps, 1,600+ agents, 1,445% inquiry surge) had no primary source and were removed.

- Only 17% of organizations have deployed AI agents; more than 60% expect to within two years ([Gartner](https://www.gartner.com/en/articles/hype-cycle-for-artificial-intelligence))
- Over 40% of agentic AI projects will be canceled by end of 2027 because of escalating costs, unclear business value or inadequate risk controls; a June 2025 prediction ([Gartner, 2025-06-25](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027))

---

## Contributing

Found a tool that belongs here? Open an issue or submit a PR.

**Rules:**
- Must fit one of the 4 layers (Orchestration, Agents, Tools, Guardrails)
- Must be actively maintained (last commit within 6 months)
- Include: name, one-line description, and link
- See [CONTRIBUTING.md](./CONTRIBUTING.md)

---

## About

Maintained by [DeeplyAgentic](https://www.deeplyagentic.com) — building smart, scalable AI systems that do the heavy lifting.

🚀 Harness AI. Reclaim Time. Amplify Impact.
