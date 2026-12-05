
"""
Compare three OpsSearch retrieval strategies:

1. Baseline cosine similarity
2. Hybrid lexical and semantic retrieval
3. Capability-aware retrieval

Evaluates 24 labelled questions using:
- Recall@3
- Mean Reciprocal Rank (MRR)
- Top-1 accuracy

Does not modify the original application.
"""

import json
from pathlib import Path

from app import api_client, get_index, embed
from evaluate import CASES as ORIGINAL_CASES
from retrieval_cases import CASES as HARD_CASES
from challenging_cases import CASES as CHALLENGING_CASES
from retrieval_rerank import rank_passages


def get_test_cases():
    original = [
        case
        for case in ORIGINAL_CASES
        if case["supported"] and case["heading"]
    ]

    return original + HARD_CASES + CHALLENGING_CASES


def evaluate(method, chunks, vectors, query_vectors, cases):
    results = []

    for case, query_vector in zip(cases, query_vectors):
        scores = vectors @ query_vector

        selected = rank_passages(
            case["question"],
            chunks,
            scores,
            method=method,
            top_k=3
        )

        retrieved = [
            chunks[int(i)]["heading"]
            for i in selected
        ]

        rank = next(
            (
                i + 1
                for i, heading in enumerate(retrieved)
                if heading == case["heading"]
            ),
            None
        )

        results.append({
            "question": case["question"],
            "expected": case["heading"],
            "retrieved": retrieved,
            "rank": rank,
            "recall_at_3": int(rank is not None),
            "reciprocal_rank": 1 / rank if rank else 0,
            "top_1": int(rank == 1)
        })

    n = len(results)

    if n == 0:
        raise ValueError("No evaluation cases found.")

    return {
        "method": method,
        "total_questions": n,
        "recall_at_3": sum(
            r["recall_at_3"] for r in results
        ) / n,
        "mrr": sum(
            r["reciprocal_rank"] for r in results
        ) / n,
        "top_1_accuracy": sum(
            r["top_1"] for r in results
        ) / n,
        "results": results
    }


def main():
    cases = get_test_cases()

    with api_client() as client:
        chunks, vectors = get_index(client)

        # Generate embeddings once for a fair comparison.
        query_vectors = embed(
            client,
            [case["question"] for case in cases],
            "RETRIEVAL_QUERY"
        )

    # Method 1: Original cosine similarity
    baseline = evaluate(
        "baseline", chunks, vectors, query_vectors, cases
    )

    # Method 2: Lexical and semantic hybrid
    hybrid = evaluate(
        "hybrid", chunks, vectors, query_vectors, cases
    )

    # Method 3: Capability-aware reranking
    capability = evaluate(
        "capability", chunks, vectors, query_vectors, cases
    )

    report = {
        "baseline": baseline,
        "hybrid": hybrid,
        "capability": capability
    }

    Path("retrieval_comparison.json").write_text(
        json.dumps(report, indent=2),
        encoding="utf-8"
    )

    print("\n===== RETRIEVAL COMPARISON =====")

    for result in (baseline, hybrid, capability):
        print(f"\nMethod: {result['method']}")
        print(f"Questions: {result['total_questions']}")
        print(f"Recall@3: {result['recall_at_3']:.3f}")
        print(f"MRR: {result['mrr']:.3f}")
        print(
            f"Top-1 Accuracy: "
            f"{result['top_1_accuracy']:.3f}"
        )

    print("\n===== RANKING CHANGES =====")

    for method_name, comparison in [
        ("hybrid", hybrid),
        ("capability", capability)
    ]:
        changes = 0

        for old, new in zip(
            baseline["results"], comparison["results"]
        ):
            if old["rank"] != new["rank"]:
                changes += 1

                print(f"\nMethod: {method_name}")
                print(f"Question: {old['question']}")
                print(f"Expected: {old['expected']}")
                print(f"Baseline rank: {old['rank']}")
                print(f"New rank: {new['rank']}")
                print(f"Retrieved: {new['retrieved']}")

        if changes == 0:
            print(
                f"\n{method_name}: "
                "No changes in expected-document rank."
            )

    print("\nReport saved: retrieval_comparison.json")


if __name__ == "__main__":
    main()
