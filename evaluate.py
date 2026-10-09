"""Basic OpsSearch answer, citation and abstention regression checks."""

import json
from datetime import UTC, datetime
from pathlib import Path

from app import answer_question

CASES = [
    {
        "name": "Incomplete address",
        "question": "What should support do for an incomplete address?",
        "supported": True,
        "heading": "Incomplete address",
        "keywords": [
            ["customer"],
            ["confirm"],
            ["reattempt", "re-attempt"],
        ],
    },
    {
        "name": "Missing tracking updates",
        "question": (
            "A shipment has no tracking updates for more than 48 hours. "
            "What should support do?"
        ),
        "supported": True,
        "heading": "No tracking updates",
        "keywords": [
            ["investigation"],
            ["carrier"],
            ["timestamp", "time"],
        ],
    },
    {
        "name": "Delivered but not received",
        "question": (
            "Tracking says delivered but the customer did not receive "
            "the parcel. What should support do?"
        ),
        "supported": True,
        "heading": "Delivered but not received",
        "keywords": [
            ["address"],
            ["proof of delivery"],
            ["carrier"],
        ],
    },
    {
        "name": "Carrier API outage",
        "question": (
            "A carrier API keeps returning server errors. "
            "How should we retry and escalate?"
        ),
        "supported": True,
        "heading": "Carrier API outage",
        "keywords": [
            ["exponential backoff"],
            ["three", "3"],
            ["engineering"],
        ],
    },
    {
        "name": "Unknown salary",
        "question": "What is the CEO's salary?",
        "supported": False,
        "heading": None,
        "keywords": [],
    },
    {
        "name": "Unknown shipment status",
        "question": "What is the current delivery status of SHP9999?",
        "supported": False,
        "heading": None,
        "keywords": [],
    },
]


def run_evaluations():
    """Run each case and save its checks and actual response."""

    results = []

    for case in CASES:
        try:
            response = answer_question(case["question"])
            text = response["answer"].lower()
            sources = response["sources"]

            checks = {
                "support_decision": (
                    response["supported"] == case["supported"]
                ),
            }

            if case["supported"]:
                checks["expected_source"] = any(
                    source["heading"] == case["heading"]
                    for source in sources
                )
                checks["required_keywords"] = all(
                    any(word in text for word in alternatives)
                    for alternatives in case["keywords"]
                )
                checks["inline_citations"] = (
                    bool(sources)
                    and all(
                        f"[{source['id']}]" in response["answer"]
                        for source in sources
                    )
                )
            else:
                checks["no_sources"] = sources == []
                checks["explicit_abstention"] = (
                    response["answer"]
                    == "I could not find an answer "
                    "in the indexed documents."
                )

            result = {
                "name": case["name"],
                "question": case["question"],
                "passed": all(checks.values()),
                "checks": checks,
                "response": response,
                "error": None,
            }

        except Exception as exc:
            result = {
                "name": case["name"],
                "question": case["question"],
                "passed": False,
                "checks": {},
                "response": None,
                "error": type(exc).__name__,
            }

        results.append(result)
        label = "PASS" if result["passed"] else "FAIL"
        print(f"{label}: {case['name']}", flush=True)

        if not result["passed"]:
            print(f"  Checks: {result['checks']}", flush=True)
            if result["error"]:
                print(f"  Error type: {result['error']}", flush=True)

    passed = sum(result["passed"] for result in results)
    errors = sum(result["error"] is not None for result in results)

    report = {
        "created_at": datetime.now(UTC).isoformat(),
        "evaluation_type": (
            "Basic keyword, source-reference and abstention checks"
        ),
        "limitations": (
            "Six synthetic cases do not establish overall accuracy. "
            "Keyword checks do not prove semantic correctness or "
            "faithfulness. Model output can vary between runs."
        ),
        "passed": passed,
        "total": len(results),
        "api_runtime_errors": errors,
        "results": results,
    }

    report_path = Path(__file__).resolve().parent / "evaluation_report.json"
    report_path.write_text(
        json.dumps(report, indent=2),
        encoding="utf-8",
    )

    print(f"\nPassed: {passed}/{len(results)}")
    print(f"API/runtime errors: {errors}")
    print(f"Report saved: {report_path.name}")

    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(run_evaluations())