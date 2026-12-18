
from backend.document_processor.embedding_generator import generate_embedding
from backend.vector_store.sqlite_store import search_chunks


def search_documents(query, top_k=3):
    """
    Search uploaded documents using semantic similarity.
    """

    if not query or not query.strip():
        raise ValueError("Search query cannot be empty!")

    # Generate embedding for user's question
    query_embedding = generate_embedding(
        query,
        task_type="RETRIEVAL_QUERY"
    )

    # Retrieve relevant chunks from SQLite
    results = search_chunks(
        query_embedding,
        top_k=top_k
    )

    return results
