
"""
Validate baseline and capability-aware retrieval
on eight separate labelled questions.
"""

from app import api_client, get_index, embed
from retrieval_rerank import rank_passages
from validation_cases import CASES


def evaluate(method, chunks, vectors, query_vectors):
    results = []

    for case, query_vector in zip(CASES, query_vectors):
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
            "rank": rank,
            "retrieved": retrieved
        })

    n = len(results)

    return {
        "method": method,
        "top_1": sum(
            r["rank"] == 1 for r in results
        ) / n,
        "recall_at_3": sum(
            r["rank"] is not None for r in results
        ) / n,
        "mrr": sum(
            1 / r["rank"] if r["rank"] else 0
            for r in results
        ) / n,
        "results": results
    }


def main():
    with api_client() as client:
        chunks, vectors = get_index(client)

        query_vectors = embed(
            client,
            [case["question"] for case in CASES],
            "RETRIEVAL_QUERY"
        )

    baseline = evaluate(
        "baseline", chunks, vectors, query_vectors
    )

    capability = evaluate(
        "capability", chunks, vectors, query_vectors
    )

    print("\n===== INDEPENDENT VALIDATION =====")

    for result in (baseline, capability):
        print(f"\nMethod: {result['method']}")
        print(f"Top-1 accuracy: {result['top_1']:.3f}")
        print(f"Recall@3: {result['recall_at_3']:.3f}")
        print(f"MRR: {result['mrr']:.3f}")

    print("\n===== INDIVIDUAL RESULTS =====")

    for old, new in zip(
        baseline["results"], capability["results"]
    ):
        print(f"\nQuestion: {old['question']}")
        print(f"Expected: {old['expected']}")
        print(f"Baseline rank: {old['rank']}")
        print(f"Capability rank: {new['rank']}")

        if old["rank"] != new["rank"]:
            print(f"New retrieval: {new['retrieved']}")


if __name__ == "__main__":
    main()
