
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
    """Create the document storage table."""

    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS documents (
                id TEXT PRIMARY KEY,
                text TEXT NOT NULL,
                embedding TEXT NOT NULL,
                page_number INTEGER,
                chunk_id INTEGER
            )
        """)

        connection.commit()


def store_chunks(chunks, embeddings):
    """Store text chunks and embeddings in SQLite."""

    if len(chunks) != len(embeddings):
        raise ValueError("Chunks and embeddings count must match.")

    if not chunks:
        raise ValueError("No chunks provided.")

    initialize_database()

    with get_connection() as connection:

        for chunk, embedding in zip(chunks, embeddings):

            connection.execute("""
                INSERT OR REPLACE INTO documents
                (id, text, embedding, page_number, chunk_id)
                VALUES (?, ?, ?, ?, ?)
            """, (
                f"chunk_{chunk['chunk_id']}",
                chunk["text"],
                json.dumps(embedding),
                chunk["page_number"],
                chunk["chunk_id"]
            ))

        connection.commit()

    print(f"Successfully stored {len(chunks)} chunks in SQLite!")


def cosine_similarity(vector_a, vector_b):
    """Calculate cosine similarity between two vectors."""

    dot_product = sum(a * b for a, b in zip(vector_a, vector_b))

    magnitude_a = math.sqrt(sum(a * a for a in vector_a))
    magnitude_b = math.sqrt(sum(b * b for b in vector_b))

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    return dot_product / (magnitude_a * magnitude_b)


def search_chunks(query_embedding, top_k=3):
    """Find the most relevant document chunks."""

    initialize_database()

    with get_connection() as connection:
        rows = connection.execute("""
            SELECT id, text, embedding, page_number, chunk_id
            FROM documents
        """).fetchall()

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
