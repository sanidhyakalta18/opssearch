
"""
Evaluate OpsSearch document retrieval.

Measures Recall@3, MRR, and per-question rankings.
Does not modify the original application.
"""

import json
from pathlib import Path

import numpy as np

from app import api_client, get_index, embed
from evaluate import CASES as ORIGINAL_CASES
from retrieval_cases import CASES as HARD_CASES
from challenging_cases import CASES as CHALLENGING_CASES


def evaluate_retrieval():
    results = []

    # Only supported questions have a known relevant document.
    test_cases = [
    case for case in ORIGINAL_CASES
    if case["supported"] and case["heading"]
] + HARD_CASES + CHALLENGING_CASES

    with api_client() as client:
        chunks, vectors = get_index(client)

        for case in test_cases:
            question = case["question"]
            expected = case["heading"]

            # Generate query embedding.
            query_vector = embed(
                client,
                [question],
                "RETRIEVAL_QUERY"
            )[0]

            # Original OpsSearch retrieval algorithm.
            scores = vectors @ query_vector
            selected = np.argsort(scores)[::-1][:3]

            retrieved = [
                chunks[int(i)]["heading"]
                for i in selected
            ]

            # Find the rank of the expected heading.
            rank = next(
                (
                    i + 1
                    for i, heading in enumerate(retrieved)
                    if heading == expected
                ),
                None
            )

            recall = 1 if rank is not None else 0
            reciprocal_rank = 1 / rank if rank else 0

            results.append({
                "question": question,
                "expected_heading": expected,
                "retrieved_headings": retrieved,
                "correct_rank": rank,
                "recall_at_3": recall,
                "reciprocal_rank": reciprocal_rank
            })

    total = len(results)

    if total == 0:
        raise RuntimeError("No labelled test cases found.")

    recall_at_3 = (
        sum(r["recall_at_3"] for r in results) / total
    )

    mrr = (
        sum(r["reciprocal_rank"] for r in results) / total
    )

    report = {
        "method": "baseline_cosine_similarity",
        "total_questions": total,
        "recall_at_3": recall_at_3,
        "mrr": mrr,
        "results": results
    }

    Path("retrieval_baseline.json").write_text(
        json.dumps(report, indent=2),
        encoding="utf-8"
    )

    print("\n===== OPSSEARCH RETRIEVAL BASELINE =====")
    print(f"Questions evaluated: {total}")
    print(f"Recall@3: {recall_at_3:.3f}")
    print(f"MRR: {mrr:.3f}")

    print("\nIndividual query results:")

    for result in results:
        print(f"\nQuestion: {result['question']}")
        print(f"Expected: {result['expected_heading']}")
        print(f"Retrieved: {result['retrieved_headings']}")
        print(f"Correct rank: {result['correct_rank']}")

    print("\nReport saved: retrieval_baseline.json")


if __name__ == "__main__":
    evaluate_retrieval()
