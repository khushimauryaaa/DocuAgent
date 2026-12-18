
import chromadb


# Create persistent ChromaDB database
client = chromadb.PersistentClient(
    path="chroma_db"
)

# Create or access document collection
collection = client.get_or_create_collection(
    name="docuagent_documents",
    metadata={"hnsw:space": "cosine"}
)


def store_chunks(chunks, embeddings):
    """
    Store document chunks and their embeddings.
    """

    if len(chunks) != len(embeddings):
        raise ValueError("Chunks and embeddings count must match.")

    if not chunks:
        raise ValueError("No chunks provided.")

    ids = [
        f"chunk_{chunk['chunk_id']}"
        for chunk in chunks
    ]

    documents = [
        chunk["text"]
        for chunk in chunks
    ]

    metadatas = [
        {
            "page_number": chunk["page_number"],
            "chunk_id": chunk["chunk_id"]
        }
        for chunk in chunks
    ]

    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print(f"Successfully stored {len(chunks)} chunks!")


def search_chunks(query_embedding, top_k=3):
    """
    Search for the most relevant document chunks.
    """

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, collection.count())
    )

    return results
