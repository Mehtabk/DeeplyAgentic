# Patterns

> Reusable architectural patterns for production agent systems.

| Pattern | Description |
|---------|-------------|
| [Architecture Patterns](./architecture-patterns.md) | The 8 canonical agent patterns — ReAct, Reflexion, Supervisor–Worker, Role-Based, Debate, Verifier–Critic, Graph-Based, Swarm. Decision matrix + framework support. |
| [Cost Routing](./cost-routing.md) | Route tasks to the cheapest model that can handle them. Illustrative savings example included. |
| [Evals as a Release Gate](./evals-as-release-gate.md) | Run judged queries on every change and block promotion below a threshold. Example: [`evals/retrieval_eval_example.py`](../evals/retrieval_eval_example.py). |

## Contributing

Add a pattern if it's:
- Something you've used in production (not theory)
- Reusable across different agent architectures
- Includes trade-offs and failure modes
