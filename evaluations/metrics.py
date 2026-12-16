from deepeval.metrics import (
    FaithfulnessMetric,
    AnswerRelevancyMetric,
    ContextualRecallMetric,
    ContextualPrecisionMetric,
    ContextualRelevancyMetric
)

from evaluations.judge import get_judge

from deepeval.metrics import GEval
from deepeval.test_case import SingleTurnParams


def get_rag_metrics():

    judge = get_judge()

    config = {
        "model": judge,
        "include_reason": True,
        "async_mode": False
    }

    return [
        FaithfulnessMetric(
            threshold=0.9,
            **config
        ),

        AnswerRelevancyMetric(
            threshold=0.8,
            **config
        ),

        ContextualRecallMetric(
            threshold=0.9,
            **config
        ),

        ContextualPrecisionMetric(
            threshold=0.8,
            **config
        ),

        ContextualRelevancyMetric(
            threshold=0.7,
            **config
        )
    ]

def get_correctness_metric():

    return GEval(
        name="Correctness",
        evaluation_steps=[
            "Compare the actual output against the expected output.",
            "Check whether all required facts are present.",
            "Penalize incorrect numerical values and contradictions.",
            "Accept equivalent wording without penalizing paraphrasing.",
            "For unanswerable questions, verify that the actual output acknowledges insufficient information."
        ],
        evaluation_params=[
            SingleTurnParams.ACTUAL_OUTPUT,
            SingleTurnParams.EXPECTED_OUTPUT
        ],
        model=get_judge(),
        threshold=0.8,
        async_mode=False
    )