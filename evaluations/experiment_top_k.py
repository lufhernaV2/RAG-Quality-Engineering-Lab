import json

from pathlib import Path
from app.retriever import build_index, retrieve


DATASET_PATH = (
    Path(__file__).resolve().parent
    / "golden_dataset.json"
)

goldens = json.loads(
    DATASET_PATH.read_text(encoding="utf-8-sig")
)

answerable_cases = [
    case for case in goldens
    if case["expected_sources"]
]


collection = build_index()


for top_k in [1, 2, 3, 4, 5]:

    recall_scores = []
    precision_scores = []

    print(f"\n{'=' * 50}")
    print(f"TOP-K: {top_k}")

    for case in answerable_cases:

        documents = retrieve(
            collection,
            case["question"],
            top_k=top_k
        )

        actual_sources = {
            doc["source"] for doc in documents
        }

        expected_sources = set(
            case["expected_sources"]
        )

        relevant_sources = (
            actual_sources & expected_sources
        )

        recall = (
            len(relevant_sources)
            / len(expected_sources)
        )

        precision = (
            len(relevant_sources)
            / len(actual_sources)
        )

        recall_scores.append(recall)
        precision_scores.append(precision)

        if case["id"] == "multi_policy":

            print("\nMulti-policy scenario:")
            print(f"Retrieved: {sorted(actual_sources)}")
            print(f"Recall: {recall:.2f}")
            print(f"Precision: {precision:.2f}")

    print(
        f"\nAverage recall: "
        f"{sum(recall_scores) / len(recall_scores):.2f}"
    )

    print(
        f"Average precision: "
        f"{sum(precision_scores) / len(precision_scores):.2f}"
    )