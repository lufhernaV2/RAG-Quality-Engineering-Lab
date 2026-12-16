from deepeval.test_case import LLMTestCase
from deepeval.metrics import (
    FaithfulnessMetric,
    ContextualRecallMetric
)

from app.retriever import build_index, retrieve
from evaluations.judge import get_judge


collection = build_index()

question = "How do I unlock my VPN account?"

expected = (
    "Employees can contact IT Support to request "
    "an immediate VPN account unlock."
)

actual = (
    "To unlock your VPN account after five consecutive "
    "failed login attempts, you can contact IT Support "
    "for an immediate account unlock."
)

retrieved = retrieve(collection, question, top_k=2)

full_context = [
    f"Source: {doc['source']}\n{doc['content']}"
    for doc in retrieved
]

focused_context = [
    "After five consecutive failed login attempts, "
    "the VPN account is locked for 30 minutes.",

    "Employees can contact IT Support to request "
    "an immediate account unlock."
]

scenarios = {
    "full_context": full_context,
    "focused_context": focused_context
}

judge = get_judge()

for name, context in scenarios.items():

    print(f"\nScenario: {name}")
    print(f"\nContext: {context}")

    test_case = LLMTestCase(
        input=question,
        expected_output=expected,
        actual_output=actual,
        retrieval_context=context
    )

    metrics = [
        FaithfulnessMetric(
            threshold=0.9,
            model=judge,
            async_mode=False
        ),
        ContextualRecallMetric(
            threshold=0.9,
            model=judge,
            async_mode=False
        )
    ]

    for metric in metrics:

        metric.measure(test_case)

        print(f"\nMetric: {metric.__class__.__name__}")
        print(f"Score: {metric.score}")
        print(f"Reason: {metric.reason}")
        print(f"Passed: {metric.is_successful()}")