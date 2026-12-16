from app.retriever import (
    build_index,
    retrieve,
    DEFAULT_TOP_K
)
from app.generator import generate_answer


def rag_pipeline(
    collection,
    question: str,
    top_k: int = DEFAULT_TOP_K
) -> dict:

    retrieved_documents = retrieve(
        collection,
        question,
        top_k
    )

    retrieval_context = [
        (
            f"Source: {document['source']}\n"
            f"{document['content']}"
        )
        for document in retrieved_documents
    ]

    answer = generate_answer(
        question,
        retrieval_context
    )

    return {
        "question": question,
        "answer": answer,
        "retrieval_context": retrieval_context,
        "retrieved_documents": retrieved_documents,
        "sources": [
            document["source"]
            for document in retrieved_documents
        ]
    }

if __name__ == "__main__":

    collection = build_index()

    questions = [
        "How do I unlock my VPN account?",

        "What are the password requirements "
        "for administrator accounts?",

        "What is the company's maternity leave policy?"
    ]

    for question in questions:

        result = rag_pipeline(
            collection,
            question,
            top_k=2
        )

        print("\n" + "=" * 60)

        print(f"Question: {result['question']}")
        print(f"\nAnswer:\n{result['answer']}")
        print(f"\nRetrieved sources: {result['sources']}")

        print("=" * 60)