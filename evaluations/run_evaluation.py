from time import perf_counter

from deepeval.test_case import LLMTestCase

from app.retriever import build_index
from app.rag_pipeline import rag_pipeline
from evaluations.metrics import get_rag_metrics


def main():

    collection = build_index()

    question = "How do I unlock my VPN account?"

    expected_output = (
        "Employees can contact IT Support "
        "to request an immediate VPN account unlock."
    )

    result = rag_pipeline(
        collection,
        question,
        top_k=2
    )

    test_case = LLMTestCase(
        input=question,
        expected_output=expected_output,
        actual_output=result["answer"],
        retrieval_context=result["retrieval_context"]
    )

    print(f"\nQuestion: {question}")
    print(f"\nExpected: {expected_output}")
    print(f"\nActual: {result['answer']}")
    print(f"\nSources: {result['sources']}")

    metrics = get_rag_metrics()

    start = perf_counter()

    for metric in metrics:

        metric_start = perf_counter()

        metric.measure(test_case)

        elapsed = perf_counter() - metric_start

        print("\n" + "=" * 50)
        print(f"Metric: {metric.__class__.__name__}")
        print(f"Score: {metric.score:.2f}")
        print(f"Threshold: {metric.threshold}")
        print(f"Passed: {metric.is_successful()}")
        print(f"Reason: {metric.reason}")
        print(f"Duration: {elapsed:.2f} seconds")

    print(
        f"\nTotal evaluation time: "
        f"{perf_counter() - start:.2f} seconds"
    )


if __name__ == "__main__":
    main()