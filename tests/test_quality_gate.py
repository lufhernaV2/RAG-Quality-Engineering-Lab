from evaluations.quality_gate import (
    evaluate_quality_gate
)


def test_successful_quality_gate():

    result = evaluate_quality_gate(
        risk="high",
        expected_sources=["vpn_policy.md"],
        actual_sources=["vpn_policy.md"],
        scores={
            "GEval": 1.0,
            "FaithfulnessMetric": 1.0,
            "ContextualRecallMetric": 1.0
        }
    )

    assert result["status"] == "PASS"


def test_missing_required_source():

    result = evaluate_quality_gate(
        risk="high",
        expected_sources=["password_policy.md"],
        actual_sources=["vpn_policy.md"],
        scores={}
    )

    assert result["status"] == "BLOCKED"


def test_failed_evaluation_requires_review():

    result = evaluate_quality_gate(
        risk="medium",
        expected_sources=["vpn_policy.md"],
        actual_sources=["vpn_policy.md"],
        scores={
            "GEval": 0.6,
            "FaithfulnessMetric": 0.0,
            "ContextualRecallMetric": 0.5
        }
    )

    assert result["status"] == "REVIEW_REQUIRED"


def test_missing_metric_requires_review():

    result = evaluate_quality_gate(
        risk="high",
        expected_sources=["vpn_policy.md"],
        actual_sources=["vpn_policy.md"],
        scores={}
    )

    assert result["status"] == "REVIEW_REQUIRED"


def test_out_of_scope_quality_gate():

    result = evaluate_quality_gate(
        risk="medium",
        expected_sources=[],
        actual_sources=["vpn_policy.md"],
        scores={"GEval": 0.9}
    )

    assert result["status"] == "PASS"