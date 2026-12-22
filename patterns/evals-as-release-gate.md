# Evals as a Release Gate

> Run judged queries or scenarios on every change. Promote only when the score
> clears a threshold you set. Block otherwise.

## The Problem

Agent and retrieval systems change often: prompts, chunking, embedding models,
tools, base models. Each change can degrade quality without any error. Output
still sounds fluent. Without a measured gate, regressions are found by users.

## The Pattern

```
 change (prompt / chunking / model / tool)
        │
        ▼
 ┌───────────────┐   judged queries or scenarios (versioned set)
 │  Run evals    │──────────────────────────────┐
 └───────┬───────┘                              │
         ▼                                      ▼
 ┌───────────────┐                     ┌────────────────┐
 │ Score vs      │◄────────────────────│ Baseline +     │
 │ threshold     │                     │ threshold      │
 └───┬───────┬───┘                     └────────────────┘
  pass│       │fail
      ▼       ▼
  promote    block (non-zero exit, report which queries regressed)
```

## Steps

1. **Build a judged set.** Representative queries (or agent scenarios) with the
   expected relevant documents or expected outcomes. Keep it in version control.
   Include known hard cases and past incidents.
2. **Pick metrics that fit the task.** Retrieval: Precision@k, MAP, nDCG@k. Agents:
   task success, tool-call correctness, groundedness judged against sources.
3. **Set a baseline and a threshold.** Record the current score; fail when a change
   drops below it minus a margin. The threshold is your own rule, set in CI.
4. **Run on every change** that can move quality, not only on releases.
5. **Version what the score depends on.** An embedding model change means a new
   index built in parallel, evaluated, then switched by alias. Different-dimension
   mismatches fail loudly; same-dimension swaps fail silently, so the eval is the
   only detector.
6. **Report per query.** A gate that only says "failed" is slow to debug.
7. **Re-check the set.** Judgments rot when documents or products change.

## Offline vs. online

The gate above is offline: it protects the release. Production drift (documents
change, users ask new things) needs sampled online scoring of live traffic as well.
Treat failures from either side as new rows for the judged set.

## Failure Modes

| Failure | Mitigation |
|---|---|
| Set too small, noisy metric | Add queries; use a margin on the threshold |
| Set never updated | Review on a schedule; add every production miss |
| Threshold tuned to pass | Change thresholds only in a reviewed commit |
| LLM judge drifts | Pin the judge model; spot-check against human labels |
| Only final answers scored | Score retrieval separately from generation |

## Platform support

The gate logic is vendor-neutral and runs in any CI. Some platforms offer managed
evaluation. For example, Amazon Bedrock AgentCore documents online, batch and
dataset evaluation, with LLM-as-judge on traces
([Evaluations](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/evaluations.html),
[release history](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/release-notes.html)).
The fail-closed rule (block on regression) is a pipeline design you add yourself,
not a documented product feature.
For OpenSearch retrieval metrics see
[evaluating search quality](https://docs.opensearch.org/latest/search-plugins/search-relevance/evaluate-search-quality/).

## Example

`evals/retrieval_eval_example.py` computes Precision@k, MAP and nDCG@k on a tiny
inline set and exits non-zero below a threshold.

## Related
- ADR-007 (Retrieval quality is measured, not scored)
- ADR-003 (Validator before output)
