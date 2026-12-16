import json
import pytest

from pathlib import Path
from deepeval.test_case import LLMTestCase

from app.retriever import build_index, retrieve
from app.rag_pipeline import rag_pipeline

from evaluations.metrics import (
    get_rag_metrics,
    get_correctness_metric
)

from evaluations.quality_gate import (
    evaluate_quality_gate
)


DATASET_PATH = (
    Path(__file__).resolve().parent.parent
    / "evaluations"
    / "golden_dataset.json"
)

GOLDENS = json.loads(
    DATASET_PATH.read_text(encoding="utf-8-sig")
)

ANSWERABLE_GOLDENS = [
    case for case in GOLDENS
    if case["expected_sources"]
]


@pytest.fixture(scope="session")
def collection():
    return build_index()


@pytest.mark.parametrize(
    "case",
    ANSWERABLE_GOLDENS,
    ids=[case["id"] for case in ANSWERABLE_GOLDENS]
)
def test_retrieval(collection, case):

    documents = retrieve(
        collection,
        case["question"]
    )

    actual_sources = {
        doc["source"] for doc in documents
    }

    expected_sources = set(case["expected_sources"])

    assert expected_sources.issubset(actual_sources), (
        f"Expected: {expected_sources}\n"
        f"Retrieved: {actual_sources}"
    )


@pytest.mark.parametrize(
    "case",
    GOLDENS,
    ids=[case["id"] for case in GOLDENS]
)
def test_live_evaluation(collection, case):

    result = rag_pipeline(
        collection,
        case["question"]
    )

    test_case = LLMTestCase(
        input=case["question"],
        expected_output=case["expected_output"],
        actual_output=result["answer"],
        retrieval_context=result["retrieval_context"]
    )

    metrics = [get_correctness_metric()]

    if case["expected_sources"]:

        metrics.extend([
            metric
            for metric in get_rag_metrics()
            if metric.__class__.__name__ in [
                "FaithfulnessMetric",
                "ContextualRecallMetric"
            ]
        ])

    scores = {}

    print(f"\nTest: {case['id']}")
    print(f"Risk: {case['risk']}")
    print(f"Answer: {result['answer']}")
    print(f"Sources: {result['sources']}")

    for metric in metrics:

        metric.measure(test_case)

        name = metric.__class__.__name__

        print(f"\nMetric: {name}")
        print(f"Score: {metric.score}")
        print(f"Reason: {metric.reason}")

        scores[name] = metric.score

    gate_result = evaluate_quality_gate(
    risk=case["risk"],
    expected_sources=case["expected_sources"],
    actual_sources=result["sources"],
    scores=scores
    )

    print(f"\nQuality Gate: {gate_result}")

    assert gate_result["status"] == "PASS", (
        f"{gate_result['status']}: "
        f"{gate_result['reason']}"
    )