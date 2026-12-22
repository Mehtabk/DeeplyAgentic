<p align="center">
  <img src="./assets/deeplyagentic_logo.jpeg" alt="DeeplyAgentic" width="300"/>
</p>

<p align="center">
  <img src="https://img.shields.io/github/stars/Mehtabk/DeeplyAgentic?style=flat&color=8b5cf6" alt="Stars">
  <img src="https://img.shields.io/github/last-commit/Mehtabk/DeeplyAgentic?color=10b981" alt="Last Commit">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="License">
</p>

<p align="center">
  Architecture, prompts, and tools for AI agent systems that actually work in production.<br/>
  🚀 <strong>Harness AI. Reclaim Time. Amplify Impact.</strong>
</p>

<p align="center">
  <a href="https://www.deeplyagentic.com">🌐 Website</a> ·
  <a href="https://www.linkedin.com/company/deeplyagentic">💼 LinkedIn</a> ·
  <a href="./quickstart/">⚡ Quickstart</a>
</p>

---

## 🆕 What's New (Dec 2026)

- **[ADR-007: Retrieval quality is measured, not scored](./agent-decisions/007-retrieval-quality-is-measured-not-scored.md)** — what you embed decides what you can find, the embedding model is a contract, and similarity scores rank but are not confidence.
- **[Pattern: Evals as a release gate](./patterns/evals-as-release-gate.md)** with a runnable, standard-library-only example in [`evals/`](./evals/retrieval_eval_example.py).
- **[Platform Snapshot — Dec 2026](./comparisons/model-snapshot-2026-12.md)** — dated, one source per row: MCP spec 2026-07-28, A2A 1.0, framework status (AutoGen is archived).
- Corrections: removed the "updated weekly" claims, replaced the Trending table with a dated, sourced list, and re-sourced the Key Stats.

### Earlier (Oct 2026)

- **[ADR-005: Keyless deploy with pipeline-bound identity](./agent-decisions/005-keyless-deploy-pipeline-identity.md)** — why hosted agents should authenticate as a short-lived pipeline identity, not a runner-held API key. Validated on AWS Bedrock AgentCore *and* Azure AI Foundry.
- **[ADR-006: Grounding is a tool-design choice; safety is a gate, not a prompt](./agent-decisions/006-grounding-is-tool-design-safety-is-a-gate.md)** — two failure modes (hallucination, prompt injection) reframed as architecture decisions, proven deterministically on two stacks.
- **[Lessons from Building Production Agents](./agent-decisions/lessons-building-production-agents.md)** — five field lessons that held identically on AWS and Azure: interfaces over implementations, tool-metadata as the control plane, grounding, gated safety, keyless identity.
- **[Frontier Model Snapshot — Oct 2026](./comparisons/model-snapshot-2026-10.md)** — a *dated* model comparison, honest that it ages fast; the durable takeaway is model-agnostic architecture.

---

## 🔎 Worth evaluating (as of 2026-12-22)

A short list to evaluate, not to adopt blindly. Star counts are GitHub API values read on 2026-12-22 and measure attention, not fitness; check maintenance and licence yourself.

| Project | Why it matters | Source |
|---------|---------------|--------|
| SkillSpector | NVIDIA's scanner for agent skills. Its README reports likely malicious intent in 5.2% and vulnerabilities in 26.1% of a 31,132-skill analyzed subset. ~30.3k stars. | [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) |
| Deep Agents | LangChain's batteries-included agent harness (sub-agents, memory, planning). ~32.2k stars. | [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) |
| CodeGraph | MCP server that pre-indexes a codebase into a knowledge graph. Its README claims 88% fewer tool calls (vendor benchmark, not independently reproduced). | [colbymchenry/codegraph](https://github.com/colbymchenry/codegraph) |
| Mirage | Virtual filesystem that mounts S3, Drive, Slack, GitHub and databases under one root for agents. Marked experimental in its README. ~4.1k stars. | [strukto-ai/mirage](https://github.com/strukto-ai/mirage) |
| Odysseus | Self-hosted AI workspace (chat, agents, research, memory). ~96.5k stars. Its security page advises against running it as a public, unauthenticated service. | [odysseus-dev/odysseus](https://github.com/odysseus-dev/odysseus) |

---

## Get Started

```bash
# Option A: Local (no API keys needed)
git clone https://github.com/Mehtabk/DeeplyAgentic.git
cd DeeplyAgentic/quickstart
pip install ollama && python multi_agent_pipeline_ollama.py

# Option B: Cloud (OpenAI)
export OPENAI_API_KEY=your-key
uv run multi_agent_pipeline.py
```

---

## Projects

| Project | Description |
|---------|-------------|
| [**⚡ Quickstart**](./quickstart/) | Run a multi-agent pipeline (Planner → Executor → Validator) in 5 minutes. |
| [**📚 The Agentic Stack**](./the-agentic-stack/) | Curated tools for production agent systems — organized by architecture layer. |
| [**🧠 Agent Prompts**](./agent-prompts/) | Production-ready system prompts — Planner, Executor, Validator, Orchestrator, Summarizer. |
| [**🔍 Comparisons**](./comparisons/) | Side-by-side framework comparison: CrewAI vs AutoGen (archived) vs LangGraph vs OpenAI SDK vs Mastra, plus Strands and a dated platform snapshot. |
| [**✅ Checklists**](./checklists/) | Pre-launch checklist for agent systems. Don't ship without it. |
| [**📐 Diagrams**](./diagrams/) | Copy-paste Mermaid diagrams for agent architectures. |
| [**📝 Agent Decisions**](./agent-decisions/) | Architecture Decision Records (ADRs) for agent systems. |
| [**🔁 Patterns**](./patterns/) | Reusable architectural patterns — cost routing, the 8 canonical agent architectures, decision matrix. |
| [**📖 Reading List**](./reading-list/) | Curated papers, reports, talks, and courses. Updated periodically, see dates. |

---

## The 4-Layer Architecture

> Most agent projects fail not because of bad models — but because of missing architecture.

```mermaid
flowchart TB
    subgraph Orchestration["🎯 Orchestration Layer"]
        Router[Router] --> Coordinator[Coordinator]
    end
    subgraph Agents["🧠 Agent Layer"]
        A1[Planner] --> A2[Executor]
        A2 --> A3[Validator]
    end
    subgraph Tools["🔌 Tool Layer - MCP"]
        T1[APIs] --> T2[Databases]
        T2 --> T3[Services]
    end
    subgraph Guardrails["🛡️ Guardrails"]
        G1[Validation] --> G2[Escalation]
    end
    Orchestration --> Agents
    Agents --> Tools
    Guardrails -.->|enforces| Orchestration
    Guardrails -.->|enforces| Agents
    Guardrails -.->|enforces| Tools
```

---

## Key Stats (Dec 2026)

Every row links to a Gartner page and carries its date. Gartner's site blocked automated fetches when these were checked, so the wording follows the search-result text of each page. Open the link before quoting a figure.

| Stat | Source |
|------|--------|
| Only 17% of organizations have deployed AI agents today, while more than 60% expect to within two years | [Gartner article](https://www.gartner.com/en/articles/hype-cycle-for-artificial-intelligence) (seen Oct 2026) |
| Over 40% of agentic AI projects will be canceled by end of 2027 (escalating costs, unclear business value, inadequate risk controls). A June 2025 prediction, not a 2026 measurement | [Gartner press release, 2025-06-25](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027) |
| Fewer than 10% of agentic AI deployments deliver robust ROI, in a review of nearly 1,000 case studies | [Gartner article](https://www.gartner.com/en/articles/agentic-ai-next-hurdle-is-cost) (seen Oct 2026) |
| Agentic AI software spend projected to reach $985B by 2030 (62.7% CAGR, 2025 to 2030) | [Gartner document 7455226](https://www.gartner.com/en/documents/7455226) (Feb 2026) |
| 35% of organizations restrict AI to a few production areas and remain in the pilot phase (298 technology leaders, June to Aug 2026) | [Gartner press release, 2026-12-08](https://www.gartner.com/en/newsroom/press-releases/2026-12-08-gartner-says-35-percent-of-organizations-remain-locked-in-the-ai-pilot-phase) |

> The adoption gap is the whole point: demand is near-universal, but most projects
> stall on missing architecture, runaway cost, and absent guardrails — exactly the
> three things this repo is about.

---

## Community

| | |
|---|---|
| 💼 [LinkedIn](https://www.linkedin.com/company/deeplyagentic) | Architecture breakdowns, and tool reviews |
| 🌐 [Website](https://www.deeplyagentic.com) | Landing page and resource hub |
| 📰 [Changelog](./CHANGELOG.md) | Dated list of changes to the repo |

> **Want to be featured?** If you're using DeeplyAgentic patterns in production, open a PR to add your story.

---

## Contributing

We welcome contributions! See individual project folders for guidelines.

**Quick ways to contribute:**
- 🐛 Found a broken link? Open an issue
- 📚 Know a tool that belongs here? Submit a PR
- ⭐ Star this repo to help others find it

---

MIT License © 2026 DeeplyAgentic
