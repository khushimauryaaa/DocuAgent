
import sqlite3
import json
import math
from pathlib import Path


# Database location
DB_PATH = Path("data/docuagent.db")


def get_connection():
    """Create database connection."""

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    return sqlite3.connect(DB_PATH)


def initialize_database():
    """Create and update the document storage table."""

    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS documents (
                id TEXT PRIMARY KEY,
                document_id TEXT,
                text TEXT NOT NULL,
                embedding TEXT NOT NULL,
                page_number INTEGER,
                chunk_id INTEGER
            )
        """)

        # Add document_id to older databases if it is missing.
        columns = [
            row[1]
            for row in connection.execute(
                "PRAGMA table_info(documents)"
            ).fetchall()
        ]

        if "document_id" not in columns:
            connection.execute("""
                ALTER TABLE documents
                ADD COLUMN document_id TEXT
            """)

        connection.execute("""
            CREATE INDEX IF NOT EXISTS idx_document_id
            ON documents(document_id)
        """)

        connection.commit()


def store_chunks(chunks, embeddings, document_id):
    """Store chunks and embeddings for a specific document."""

    if len(chunks) != len(embeddings):
        raise ValueError("Chunks and embeddings count must match.")

    if not chunks:
        raise ValueError("No chunks provided.")

    if not document_id:
        raise ValueError("Document ID is required.")

    initialize_database()

    with get_connection() as connection:

        for chunk, embedding in zip(chunks, embeddings):

            unique_id = f"{document_id}_chunk_{chunk['chunk_id']}"

            connection.execute("""
                INSERT OR REPLACE INTO documents
                (id, document_id, text, embedding, page_number, chunk_id)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                unique_id,
                document_id,
                chunk["text"],
                json.dumps(embedding),
                chunk["page_number"],
                chunk["chunk_id"]
            ))

        connection.commit()

    print(f"Successfully stored {len(chunks)} chunks in SQLite!")


def cosine_similarity(vector_a, vector_b):
    """Calculate cosine similarity between two vectors."""

    if len(vector_a) != len(vector_b):
        raise ValueError("Embedding dimensions must match.")

    dot_product = sum(a * b for a, b in zip(vector_a, vector_b))

    magnitude_a = math.sqrt(sum(a * a for a in vector_a))
    magnitude_b = math.sqrt(sum(b * b for b in vector_b))

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    return dot_product / (magnitude_a * magnitude_b)


def search_chunks(query_embedding, document_id, top_k=3):
    """Search only within the specified document."""

    if not document_id:
        raise ValueError("Document ID is required.")

    if top_k <= 0:
        raise ValueError("top_k must be positive.")

    initialize_database()

    with get_connection() as connection:

        rows = connection.execute("""
            SELECT id, text, embedding, page_number, chunk_id
            FROM documents
            WHERE document_id = ?
        """, (document_id,)).fetchall()

    results = []

    for row in rows:

        stored_embedding = json.loads(row[2])

        similarity = cosine_similarity(
            query_embedding,
            stored_embedding
        )

        results.append({
            "id": row[0],
            "text": row[1],
            "page_number": row[3],
            "chunk_id": row[4],
            "similarity": similarity
        })

    results.sort(
        key=lambda item: item["similarity"],
        reverse=True
    )

    return results[:top_k]
