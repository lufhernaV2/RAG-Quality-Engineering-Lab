import chromadb
from uuid import uuid4

from app.ingest import load_documents
from app.embeddings import embed_documents, embed_query

DEFAULT_TOP_K = 3


def build_index():
    documents = load_documents()

    if not documents:
        raise ValueError("No documents found in knowledge base")

    texts = [
        document["content"]
        for document in documents
    ]

    vectors = embed_documents(texts)

    client = chromadb.EphemeralClient()

    collection = client.create_collection(
        name=f"it_policies_{uuid4().hex}",
        embedding_function=None,
        configuration={
            "hnsw": {"space": "cosine"}
        }
    )

    collection.add(
        ids=[
            document["id"]
            for document in documents
        ],
        documents=texts,
        embeddings=vectors,
        metadatas=[
            {"source": document["source"]}
            for document in documents
        ]
    )

    return collection


def retrieve(collection, question: str, top_k: int = DEFAULT_TOP_K):

    if not question.strip():
        raise ValueError("Question cannot be empty")

    if top_k < 1:
        raise ValueError("top_k must be at least 1")

    query_vector = embed_query(question)

    results = collection.query(
        query_embeddings=[query_vector],
        n_results=min(top_k, collection.count()),
        include=["documents", "metadatas", "distances"]
    )

    retrieved_documents = []

    for i in range(len(results["ids"][0])):

        retrieved_documents.append({
            "id": results["ids"][0][i],
            "source": results["metadatas"][0][i]["source"],
            "content": results["documents"][0][i],
            "distance": results["distances"][0][i]
        })

    return retrieved_documents


if __name__ == "__main__":

    collection = build_index()

    print(f"Indexed documents: {collection.count()}")

    question = (
    "I cannot access internal company systems "
    "from home after several unsuccessful login attempts."
    )

    print(f"\nQuestion: {question}")

    retrieved = retrieve(
        collection,
        question,
        top_k=2
    )

    for i, document in enumerate(retrieved, start=1):

        print(f"\nResult #{i}")
        print(f"Source: {document['source']}")

        print(
            f"Distance: {document['distance']:.4f}"
        )

        print(f"Content:\n{document['content']}")