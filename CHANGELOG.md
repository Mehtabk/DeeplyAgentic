# Changelog

All notable changes to DeeplyAgentic are documented here.

---

## [2026-12-22]

### Added
- `agent-decisions/007-retrieval-quality-is-measured-not-scored.md` — ADR-007: what you embed decides what you can find, the embedding model is a contract, scores rank but are not confidence, judge with query sets and nDCG/MAP/Precision@k.
- `patterns/evals-as-release-gate.md` — pattern for judged-query release gates with thresholds and re-embed on model change.
- `evals/retrieval_eval_example.py` and `evals/README.md` — standard-library-only retrieval eval that exits non-zero below a threshold.
- `comparisons/model-snapshot-2026-12.md` — dated platform snapshot (protocols, frameworks, platforms), one source per row, no model versions.
- ADR index rows 4 to 6 in `agent-decisions/README.md` (missing so far) and row 7.
- "Worth evaluating (as of 2026-12-22)" list in the README: 5 rows, each with a source link.
- `gate-demo/` — standard-library-only, deterministic demo of ADR-006 (human approval gate vs injected write) with 8 unit tests.
- CI (`.github/workflows/ci.yml`): retrieval eval gate, gate-demo tests and a link check (`.github/scripts/check_links.sh`).
- `assets/social-preview.png` and `.html` (the owner uploads the image in repo Settings).
- Quickstart dependencies pinned (`openai-agents>=0.29,<1.0`, optional `ollama` extra, `[dependency-groups]` dev tools).

### Changed
- AutoGen is marked archived (was "maintenance mode"); Microsoft Agent Framework linked as successor. Framework release lines, MCP spec revision (2026-07-28) and A2A 1.0 updated in comparisons, patterns and the reading list.
- Key Stats re-sourced with a Gartner link and date per row; the $206.5B row and the May 2026 stats in `the-agentic-stack` were removed because no primary source was found.
- Star counts re-read from the GitHub API on 2026-12-22 and labelled approximate.
- Corrected the Deep Agents link (`langchain-ai/deepagents`), CodeGraph (`colbymchenry/codegraph`, vendor-claimed 88% fewer tool calls), SkillSpector (5.2% of 31,132 analyzed skills) and Odysseus (`odysseus-dev/odysseus`).
- `patterns/cost-routing.md`: cost example reworded as illustrative.
- Quickstart is now a sequential Planner → Executor → Validator pipeline (a handoff did not force the Validator to run); API-key and Ollama checks, `OLLAMA_MODEL` override.
- Prompt hardening: Validator, Executor and Summarizer treat reviewed content as data; Executor gets approval and idempotency rules; Executor no longer reports an invented "time taken".
- Dated notes on ADR-002 (MCP spec 2026-07-28), ADR-004 (figures not re-verified), ADR-005 and ADR-006 (Microsoft Foundry rename); ADR-003 unsourced claims removed; lessons updated.
- Launch checklist: new controls for code-level gates, scoped identities, MCP and skill supply chain, online evals.
- Link redirects updated (Claude Code docs, NeMo Guardrails, Agent Squad, Claude Flow, OpenSandbox, contextual retrieval, AgentCore release notes, LangChain blog); diagram titles no longer show escaped emoji.

### Removed
- "Trending" table (stale, partly wrong), the `awesome.re` badge (repo is not listed) and the "weekly" update claims.

---

## [2026-10-29]

### Added
- `agent-decisions/005-keyless-deploy-pipeline-identity.md` — ADR-005: deploy agents with a short-lived pipeline-bound identity instead of runner-held API keys. Validated on AWS Bedrock AgentCore and Azure AI Foundry.
- `agent-decisions/006-grounding-is-tool-design-safety-is-a-gate.md` — ADR-006: grounding is a property of the tool set, not the model; safety is a code-level gate, not a prompt instruction. Proven deterministically across both stacks.
- "What's New" section in README highlighting the latest ADRs.

### Changed
- Refreshed "Key Stats" to verified Oct 2026 Gartner figures (adoption gap, cancellation rate, ROI, spend forecasts); replaces the stale May 2026 table.
- Relabelled "Trending This Week" → "Trending" to match the repo's actual update cadence.

---

## [2026-06-20]

### Added
- `patterns/architecture-patterns.md` — The 8 canonical agent architecture patterns (ReAct, Reflexion, Supervisor–Worker, Role-Based Team, Debate, Verifier–Critic, Graph-Based, Swarm) with decision matrix, framework support matrix, production composition guide, and common failure modes

---

## [2026-06-09]

### Added
- Claude Fable 5 to Trending This Week and Agentic Stack (Layer 3: Agents)
- Skills.sh to Trending This Week and Agentic Stack (Layer 3: Agents)
- ADR-004: Why Fable 5 for long-running agentic tasks
- `patterns/` folder with cost-routing pattern

### Changed
- Updated Key Stats section date reference

---

## [2026-05-28]

### Added
- Claude Opus 4.8 Dynamic Workflows reference
- LiteParse v2 to reading list
- OpenSandbox to Guardrails Layer
- Obsidian Second Brain to reading list

---

## [2026-05-16]

### Added
- Mirage virtual filesystem to Trending + Tool Layer
- Deep Agents (LangChain) to Trending
- Hermes Agent to Trending
- CodeGraph MCP server to Trending + Tool Layer
- Second-Me to Trending + Agent Layer
- Framework comparison: CrewAI vs AutoGen vs LangGraph vs OpenAI SDK vs Mastra
- Ollama quickstart (`multi_agent_pipeline_ollama.py`)

---

## [2026-05-15]

### Added
- Initial release
- 4-layer architecture (Orchestration → Agents → Tools → Guardrails)
- Quickstart multi-agent pipeline (Planner → Executor → Validator)
- 5 production agent prompts
- 3 Architecture Decision Records
- Pre-launch checklist
- Mermaid diagrams
- Reading list (papers, reports, talks)
- Landing page at deeplyagentic.com
