# Evals

> Small, runnable examples for measuring agent and retrieval quality.

| File | What it does |
|------|--------------|
| [`retrieval_eval_example.py`](./retrieval_eval_example.py) | Standard-library-only retrieval eval on a tiny synthetic query set. Computes Precision@k, MAP@k and nDCG@k and exits non-zero when the score falls below a threshold. |

```bash
python3 evals/retrieval_eval_example.py   # exit 0 = pass, exit 1 = below threshold
```

Background: [ADR-007](../agent-decisions/007-retrieval-quality-is-measured-not-scored.md) and the
[Evals as a Release Gate](../patterns/evals-as-release-gate.md) pattern.
