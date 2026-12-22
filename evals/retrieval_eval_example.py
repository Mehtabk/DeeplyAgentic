#!/usr/bin/env python3
"""Tiny retrieval eval: Precision@k, MAP and nDCG@k on an inline judged set.

Stdlib only, no network, no API keys. Exits 1 if mean nDCG@k < THRESHOLD.
Run:  python3 retrieval_eval_example.py          (gate)
      python3 retrieval_eval_example.py --self-check
shortcut: binary/graded judgments in a dict and a toy set; use a versioned
judgment file and far more queries in real use.
"""
import math
import sys

K = 3
THRESHOLD = 0.80  # your own CI rule, not a product feature

# query -> {doc_id: relevance grade (0 = not relevant)}
JUDGMENTS = {
    "reset password": {"d1": 3, "d4": 1},
    "invoice pdf": {"d2": 3},
    "cancel plan": {"d3": 2, "d5": 1},
}
# query -> ranked doc ids returned by the system under test
RESULTS = {
    "reset password": ["d1", "d9", "d4", "d7"],
    "invoice pdf": ["d2", "d8", "d6"],
    "cancel plan": ["d3", "d5", "d1"],
}


def precision_at_k(ranked, rel, k):
    return sum(1 for d in ranked[:k] if rel.get(d, 0) > 0) / k


def average_precision(ranked, rel, k):
    hits, total = 0, 0.0
    for i, d in enumerate(ranked[:k], 1):
        if rel.get(d, 0) > 0:
            hits += 1
            total += hits / i
    denom = min(sum(1 for g in rel.values() if g > 0), k)
    return total / denom if denom else 0.0


def dcg(grades):
    return sum((2 ** g - 1) / math.log2(i + 2) for i, g in enumerate(grades))


def ndcg_at_k(ranked, rel, k):
    ideal = dcg(sorted(rel.values(), reverse=True)[:k])
    return dcg([rel.get(d, 0) for d in ranked[:k]]) / ideal if ideal else 0.0


def evaluate(results, judgments, k):
    n = len(judgments)
    p = sum(precision_at_k(results[q], judgments[q], k) for q in judgments) / n
    m = sum(average_precision(results[q], judgments[q], k) for q in judgments) / n
    g = sum(ndcg_at_k(results[q], judgments[q], k) for q in judgments) / n
    return p, m, g


def self_check():
    rel = {"a": 1}
    assert ndcg_at_k(["a", "x"], rel, 2) == 1.0
    assert ndcg_at_k(["x", "y"], rel, 2) == 0.0
    assert precision_at_k(["a", "x"], rel, 2) == 0.5
    assert average_precision(["x", "a"], rel, 2) == 0.5
    # graded: better order must score higher
    r = {"a": 3, "b": 1}
    assert ndcg_at_k(["a", "b"], r, 2) > ndcg_at_k(["b", "a"], r, 2)
    print("self-check ok")


def main():
    if "--self-check" in sys.argv:
        self_check()
        return 0
    self_check()
    p, m, g = evaluate(RESULTS, JUDGMENTS, K)
    print(f"Precision@{K}={p:.3f}  MAP@{K}={m:.3f}  nDCG@{K}={g:.3f}  (threshold {THRESHOLD})")
    if g < THRESHOLD:
        print("FAIL: nDCG below threshold, blocking release")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
