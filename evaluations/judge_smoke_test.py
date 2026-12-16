from deepeval.test_case import LLMTestCase
from deepeval.metrics import FaithfulnessMetric

from evaluations.judge import get_judge


question = (
    "How long is my VPN account locked "
    "after five failed login attempts?"
)

context = [
    "VPN accounts are locked for 30 minutes "
    "after five consecutive failed login attempts."
]

scenarios = {
    "correct_answer": (
        "Your VPN account is locked for 30 minutes."
    ),
    "incorrect_answer": (
        "Your VPN account is locked for 24 hours."
    )
}

judge = get_judge()

for name, answer in scenarios.items():

    test_case = LLMTestCase(
        input=question,
        actual_output=answer,
        retrieval_context=context
    )

    metric = FaithfulnessMetric(
        threshold=0.9,
        model=judge,
        include_reason=True,
        async_mode=False
    )

    metric.measure(test_case)

    print("\n" + "=" * 50)
    print(f"Scenario: {name}")
    print(f"Answer: {answer}")
    print(f"Score: {metric.score}")
    print(f"Reason: {metric.reason}")
    print(f"Passed: {metric.is_successful()}")