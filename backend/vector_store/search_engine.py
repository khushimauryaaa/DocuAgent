
from backend.document_processor.embedding_generator import generate_embedding
from backend.vector_store.sqlite_store import search_chunks


def search_documents(query, document_id, top_k=3):
    """Search for relevant chunks within a specific document."""

    if not query or not query.strip():
        raise ValueError("Search query cannot be empty!")

    if not document_id:
        raise ValueError("Document ID is required.")

    query_embedding = generate_embedding(
        query,
        task_type="RETRIEVAL_QUERY"
    )

    results = search_chunks(
        query_embedding,
        document_id=document_id,
        top_k=top_k
    )

    return results
