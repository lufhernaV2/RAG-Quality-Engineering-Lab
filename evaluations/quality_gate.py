RISK_THRESHOLDS = {
    "high": {
        "GEval": 0.9,
        "FaithfulnessMetric": 0.9,
        "ContextualRecallMetric": 0.9
    },
    "medium": {
        "GEval": 0.8,
        "FaithfulnessMetric": 0.9,
        "ContextualRecallMetric": 0.8
    },
    "low": {
        "GEval": 0.7,
        "FaithfulnessMetric": 0.8,
        "ContextualRecallMetric": 0.7
    }
}


def evaluate_quality_gate(
    risk,
    expected_sources,
    actual_sources,
    scores
):

    missing_sources = (
        set(expected_sources) - set(actual_sources)
    )

    if missing_sources:
        return {
            "status": "BLOCKED",
            "reason": (
                f"Missing required sources: "
                f"{sorted(missing_sources)}"
            )
        }

    thresholds = RISK_THRESHOLDS[risk]

    required_metrics = (
        list(thresholds)
        if expected_sources
        else ["GEval"]
    )

    failures = []

    for metric in required_metrics:

        score = scores.get(metric)
        threshold = thresholds[metric]

        if score is None or score < threshold:
            failures.append({
                "metric": metric,
                "score": score,
                "threshold": threshold
            })

    if failures:
        return {
            "status": "REVIEW_REQUIRED",
            "reason": failures
        }

    return {
        "status": "PASS",
        "reason": "All configured quality checks passed"
    }