# ADR-007: Retrieval Quality Is Measured, Not Scored

## Status
Accepted (Dec 2026)

## Context
Teams building retrieval for agents (vector or hybrid search) tend to judge it by
eye and by similarity score: the top hit looks right and the score is 0.87, so it
ships. Later the answer quality drifts and the model gets blamed, although the
model never saw the right chunk. We worked through a hands-on semantic-search lab
(vector index plus a hosted embedding model) and checked the claims below against
primary sources. The practice is vendor-neutral; the examples use OpenSearch because
its docs state the formulas.

## Decision
1. **Decide deliberately what you embed.** Chunk boundaries and the fields that get
   vectors set a ceiling on what can be found.
2. **Treat the embedding model as a contract.** Pin the model ID and dimension in
   index metadata. Re-embed (new index, switch an alias) on any model change.
3. **Use scores to rank, never as confidence.** Do not threshold or display
   "87% relevant".
4. **Judge retrieval with a curated query set and rank metrics** (Precision@k, MAP,
   nDCG@k) on every change, and fail the build when nDCG@k drops below your
   baseline. See `patterns/evals-as-release-gate.md` and
   `evals/retrieval_eval_example.py`.

## Rationale

**What you embed decides what you can find.**
Anthropic's [Contextual Retrieval research](https://www.anthropic.com/research/contextual-retrieval)
reports that traditional chunking often destroys context. Measured on top-20
retrieval across several domains, with one embedding model, the rate of *failed
top-20 retrievals* fell from 5.7% to 3.7% with contextual embeddings, to 2.9% with
contextual embeddings plus contextual BM25, and to 1.9% with a reranker added. These
are failure rates for top-20 retrieval, not answer accuracy, and they come from one
vendor's benchmark. AWS also recommends splitting documents into logical segments
for retrieval even when the model accepts long input
([Titan embeddings docs](https://docs.aws.amazon.com/bedrock/latest/userguide/titan-embedding-models.html)).

**The embedding model is a contract.**
Per an [AWS Builder Center article on updating embedding models](https://builder.aws.com/content/34l17SHJb0MNL1uErU8hyi6jCby/best-practices-for-updating-embedding-models-in-opensearch-indices)
(Jan 2026):
- A different dimension fails loudly: OpenSearch rejects new documents with a
  "Vector dimension mismatch" error, and the dimension of an existing `knn_vector`
  field cannot be changed.
- The same dimension from a different model is accepted without error. The vector
  spaces are not aligned, so scores become meaningless and quality degrades
  silently. The article describes this qualitatively; we found no benchmark.
- The article recommends blue-green re-indexing with aliases, or dual writes.
We did not find a primary source for the exact query-time error on a mismatch; test
it in your own setup before relying on it.

**Scores rank; they are not calibrated confidence.**
The OpenSearch [vector spaces page](https://docs.opensearch.org/latest/mappings/supported-field-types/knn-spaces/)
defines the score as a transform of a distance d:

| Space | Score |
|---|---|
| cosine (`cosinesimil`, d = 1 - cos) | (2 - d) / 2 |
| l2 (squared Euclidean) | 1 / (1 + d) |

Both are monotonic in distance, so they order results for one query. The docs do not
call them "not confidence"; that follows from the formulas. Scale also depends on
space type and model geometry, so scores are not comparable across models (our
inference, not stated by the docs).

**Measure with judgments.**
The OpenSearch [search quality evaluation docs](https://docs.opensearch.org/latest/search-plugins/search-relevance/evaluate-search-quality/)
list Coverage@k, Precision@k, MAP@k and NDCG@k. The
[Search Relevance Workbench](https://docs.opensearch.org/latest/search-plugins/search-relevance/using-search-relevance-workbench/)
(introduced in OpenSearch 3.1) provides query sets, judgment lists and experiments.
Whether it is available on managed or serverless offerings is unverified. We found
no built-in pass/fail regression threshold: **the threshold is your own CI rule**,
not a product feature. Recall@k and MRR are not in that docs list; if you use them,
compute them in your own harness.

## Consequences
**Positive:**
- Retrieval regressions (a chunking change, a model swap, drifting documents) show
  up as a number before users see wrong answers.
- Model swaps become a planned re-index, not a silent quality loss.

**Trade-offs:**
- Someone has to build and maintain the judged query set. Judgments go stale when
  the corpus changes.
- A small query set gives noisy metrics; set thresholds with a margin and review
  the set regularly.
- Re-embedding costs compute and needs parallel indices during the switch.

## Alternatives Considered
- **Score cut-off ("only use hits above 0.8").** Rejected: the score has no fixed
  meaning across queries, spaces or models.
- **Eyeball spot checks.** Fine for exploration, not a regression guard.
- **LLM-as-judge on final answers only.** Useful, but it cannot tell a retrieval
  miss from a generation error. Measure retrieval separately.

## Related
- ADR-003 (Validator before output): the same instinct applied to correctness.
- ADR-006 (Grounding is tool design): a fluent answer is not a grounded one.
- `patterns/evals-as-release-gate.md`
