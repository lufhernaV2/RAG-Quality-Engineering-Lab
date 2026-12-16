import ollama

from app.ingest import load_documents

EMBEDDING_MODEL = "nomic-embed-text"

# this function is used during ingestion to convert our knowledge base docs into vector embeddings that can be stored in a vector database for semantic search
def embed_documents(texts: list[str]) -> list[list[float]]:
    inputs = [
        f"search_document: {text}"
        for text in texts
    ]

    response = ollama.embed(
        model=EMBEDDING_MODEL,
        input=inputs
    )

    return response.embeddings

# this function is used during retrieval to convert a user query into a vector embedding that can be compared against the document embeddings in the vector database
def embed_query(question: str) -> list[float]:
    response = ollama.embed(
        model=EMBEDDING_MODEL,
        input=f"search_query: {question}"
    )

    return response.embeddings[0]


if __name__ == "__main__":
    documents = load_documents()

    texts = [
        document["content"]
        for document in documents
    ]

    vectors = embed_documents(texts)

    print(f"Documents embedded: {len(vectors)}")
    print(f"Vector dimensions: {len(vectors[0])}")
    print(f"First 10 values: {vectors[0][:10]}")

    query_vector = embed_query(
        "How do I unlock my VPN account?"
    )

    print(f"Query dimensions: {len(query_vector)}")