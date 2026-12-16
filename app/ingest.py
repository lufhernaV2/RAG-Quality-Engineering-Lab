from pathlib import Path

KNOWLEDGE_BASE = (
    Path(__file__).resolve().parent.parent / "knowledge_base"
)


def load_documents():
    documents = []

    for file in sorted(KNOWLEDGE_BASE.glob("*.md")):
        text = file.read_text(encoding="utf-8-sig").strip()

        if not text:
            continue

        documents.append({
            "id": file.stem,
            "source": file.name,
            "content": text
        })

    return documents


if __name__ == "__main__":
    documents = load_documents()

    print(f"Documents loaded: {len(documents)}")

    for document in documents:
        print(document["source"])