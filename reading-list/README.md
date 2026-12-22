# Agentic AI Reading List

> Curated papers, articles, talks, and resources on building AI agent systems.

Updated periodically — see dates. Star this repo to follow along.

---

## Foundational Papers

| Paper | Year | Key Insight |
|-------|------|-------------|
| [ReAct: Synergizing Reasoning and Acting](https://arxiv.org/abs/2210.03629) | 2022 | Interleaving reasoning traces with tool actions |
| [Toolformer](https://arxiv.org/abs/2302.04761) | 2023 | LLMs learning to use tools autonomously |
| [Generative Agents](https://arxiv.org/abs/2304.03442) | 2023 | Believable simulacra with memory and reflection |
| [Voyager](https://arxiv.org/abs/2305.16291) | 2023 | Lifelong learning agent with skill library |
| [AutoGen](https://arxiv.org/abs/2308.08155) | 2023 | Multi-agent conversation framework |
| [Chain-of-Thought Prompting](https://arxiv.org/abs/2201.11903) | 2022 | Step-by-step reasoning improves complex tasks |
| [Self-Refine](https://arxiv.org/abs/2303.17651) | 2023 | Iterative self-feedback without human input |
| [BES: Backward-Forward Evolutionary Search](https://github.com/Embodied-Minds-Lab/BES) | 2025 | Self-improving AI on hard reasoning — forward recombination + backward sub-goal decomposition beats standard post-training |

## Architecture & Orchestration

| Resource | Type | Topic |
|----------|------|-------|
| [Building Effective Agents (Anthropic)](https://www.anthropic.com/research/building-effective-agents) | Guide | Patterns for reliable agent systems |
| [OpenAI Multi-Agent Research](https://cdn.openai.com/papers/practices-for-governing-agentic-ai-systems.pdf) | Paper | Governance of agentic systems |
| [Microsoft AutoGen Paper](https://arxiv.org/abs/2308.08155) | Paper | Multi-agent orchestration patterns (the framework itself is now archived) |
| [LangGraph Documentation](https://langchain-ai.github.io/langgraph/) | Docs | Stateful agent workflows |
| [Model Context Protocol Spec](https://modelcontextprotocol.io/) | Spec | Standard for agent-tool communication. Current revision 2026-07-28 ([changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)) |
| [A2A Protocol](https://github.com/a2aproject/A2A) | Spec | Agent-to-agent protocol; v1.0.0 released 2026-03-12 |
| [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) | Security | Ten risk categories for agentic systems |
| [NIST AI Agent Standards Initiative](https://www.nist.gov/caisi/ai-agent-standards-initiative) | Standards | Agent interoperability, security and identity (launched 2026-02-17) |
| [AWS re:Invent 2026 agent recap](https://aws.amazon.com/blogs/machine-learning/reinvent-2026-recap-control-ai-costs-and-govern-agent-fleets-with-amazon-bedrock-agentcore-and-strands/) | Vendor recap | Cost controls and fleet governance for agents (previews, vendor claims) |
| [OpenSearch 3.10 release post](https://opensearch.org/blog/explore-opensearch-3-10/) | Release notes | Hybrid fusion mode and Agent Traces (2026-11-19) |
| [OX Security: Plug and Pray](https://www.ox.security/reports/plug-and-pray-how-ai-is-changing-software-supply-chain-attacks/) | Vendor research | Supply-chain attacks on MCP servers and agent skills (542,207 components analysed) |

## Open-Source Tools & Projects

| Project | Stars (approx, GitHub API, 2026-12-22) | Description |
|---------|-------|-------------|
| [OpenSandbox](https://github.com/opensandbox-group/OpenSandbox) | — | Secure sandbox runtime for coding agents — Docker/K8s backends, gVisor/Kata/Firecracker isolation, egress policy, MCP server, audit trails |
| [LiteParse v2](https://github.com/run-llama/liteparse) | — | Fastest open-source PDF parser — 457 pages in 0.7s, Rust core, 50+ doc types, runs local on Python/Node/browser/edge |
| [Mirage](https://github.com/strukto-ai/mirage) | ~4k | Virtual filesystem mounting S3, Drive, Slack, Gmail, GitHub, Notion, Postgres — agents use bash commands, snapshot/rollback workspaces |
| [Obsidian Second Brain](https://github.com/eugeniughelbur/obsidian-second-brain) | — | Writable agent memory via Obsidian — 43 commands, mutation over accumulation, works across Claude Code, Codex, Gemini, OpenCode |
| [Deep Agents](https://github.com/langchain-ai/deepagents) | ~32k | LangChain's open-source agent harness — any LLM, sub-agents, persistent memory, checkpointing, MCP support |
| [Strands Agents](https://github.com/strands-agents) | — | AWS's open-source agent SDK (Apache 2.0, Python + TS) — model-driven: the LLM owns the reasoning loop. Model-agnostic, runs anywhere (Lambda/Fargate/AgentCore); the Strands *harness* ships production-ready defaults |
| [Hermes Agent](https://github.com/nesquena/hermes-webui) | — | Persistent AI assistant with memory across sessions — web + CLI + 10 messaging platforms, scheduled offline jobs |
| [Second-Me](https://github.com/mindverse/Second-Me) | ~16k | Build your AI clone — trains on your memories, runs fully offline, deploys to decentralized networks |
| [CodeGraph](https://github.com/colbymchenry/codegraph) | ~81k | MCP server that pre-indexes codebases into a knowledge graph — README claims 88% fewer tool calls (vendor benchmark) |
| [Transformer Explainer](https://github.com/poloclub/transformer-explainer) | — | Interactive visualization of GPT-2 running live in your browser — see embeddings, attention, and token ranking in real time |
| [CrewAI](https://github.com/crewAIInc/crewAI) | ~62k | Multi-agent orchestration framework |
| [OpenHands](https://github.com/OpenHands/OpenHands) | ~96k | AI-driven development platform — SDK, CLI, RBAC, Kubernetes, GitHub/GitLab/Slack/Jira integrations |
| [SkillSpector](https://github.com/NVIDIA/SkillSpector) | ~30k | NVIDIA's security scanner for agent skills — detects vulnerabilities, malicious patterns, risk scores. LangGraph workflow, SARIF output |
| [Skills Best Practices](https://github.com/mgechev/skills-best-practices) | — | Definitive guide to structuring agent skills — folder conventions, lazy loading, description triggers, 500-line max |
| [AI Engineering From Scratch](https://github.com/rohitg00/ai-engineering-from-scratch) | — | 230+ lessons across 20 phases — math to agents, MCP, swarms. Python, TypeScript, Rust, Julia |
| [LangGraph](https://github.com/langchain-ai/langgraph) | ~47k | Build agents as stateful graphs |
| [AutoGen](https://github.com/microsoft/autogen) | ~62k | Archived by Nov 2026 (no fixes, no new features); use Microsoft Agent Framework for new builds |
| [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) | ~31k | Lightweight multi-agent workflows |
| [Haystack](https://github.com/deepset-ai/haystack) | ~27k | Production RAG & agent pipelines |

## Industry Reports (2026)

Figures below are the publishers' own claims as of their publication dates; they were not independently re-verified in Dec 2026.

| Report | Source | Key Finding |
|--------|--------|-------------|
| [Global AI Diffusion Report](https://blogs.microsoft.com/on-the-issues/2026/05/07/the-state-of-global-ai-diffusion-in-2026/) | Microsoft | 17.8% global AI adoption, 4% work usage |
| [IBM Think 2026](https://www.ibm.com/think/news/think-2026-ai-recap) | IBM | 1,600+ agents per enterprise by year-end |
| [Salesforce Connectivity Report 2026](https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/) | Salesforce | Orgs average 12 agents, 67% growth projected |
| [Agentic AI Poised for Progress](https://www.cio.com/article/4116514/agentic-ai-poised-for-progress-in-2026-if-cios-get-it-right.html) | CIO/Gartner | Repeats Gartner's prediction that over 40% of agentic AI projects will be canceled by end of 2027 |

## Talks & Videos

| Talk | Speaker | Topic |
|------|---------|-------|
| [Code w/ Claude 2026 — Full Playlist (15 talks)](https://youtube.com/playlist?list=PLmWCw1CzcFinm44PAkEoR2glf-iNPhulP) | Anthropic | Subagents, MCP, scaling to real codebases, managed agents, proactive workflows |
| [Spec-Driven Development: How AI Changed Everything](https://lnkd.in/eAqVETdw) | Simon Martinelli | Why specs matter more with AI agents |
| [Agentic RAG with OpenAI Agents SDK + MCP](https://www.linkedin.com/in/eddonner) | Ed Donner | Building RAG agents with MCP servers |

## Free Courses

| Course | Provider | Level |
|--------|----------|-------|
| [Introduction to Agent Skills](https://anthropic.skilljar.com/introduction-to-agent-skills) | Anthropic Academy | Beginner |
| [Introduction to MCP](https://anthropic.skilljar.com/introduction-to-model-context-protocol) | Anthropic Academy | Intermediate |
| [MCP: Advanced Topics](https://anthropic.skilljar.com/model-context-protocol-advanced-topics) | Anthropic Academy | Advanced |
| [Claude Code in Action](https://anthropic.skilljar.com/claude-code-in-action) | Anthropic Academy | Intermediate |
| [Claude with the Anthropic API](https://anthropic.skilljar.com/claude-with-the-anthropic-api) | Anthropic Academy | Intermediate |

## Newsletters & Blogs

| Name | Focus |
|------|-------|
| [Anthropic Research Blog](https://www.anthropic.com/research) | Agent safety, capabilities |
| [LangChain Blog](https://www.langchain.com/blog) | Agent frameworks, LangGraph |
| [Hugging Face Blog](https://huggingface.co/blog) | Open-source AI, trends |
| [ByteByteGo](https://blog.bytebytego.com/) | System design + AI architecture |

---

## Contributing

Found something that belongs here? Open a PR.

**Format:** `| [Title](url) | Type/Source | One-line description |`

**Rules:**
- Must be directly relevant to building agent systems
- Prefer primary sources over summaries
- No paywalled content without a free alternative

---

*Last updated: 2026-12-22*
