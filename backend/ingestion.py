
from backend.document_processor.pdf_loader import extract_text_from_pdf
from backend.document_processor.text_chunker import chunk_text
from backend.document_processor.embedding_generator import generate_embedding
from backend.vector_store.sqlite_store import store_chunks


def process_document(pdf_path, document_id):
    """Process a PDF and store its chunks under a unique document ID."""

    print("Loading PDF...")
    pages = extract_text_from_pdf(pdf_path)

    print("Creating text chunks...")
    chunks = chunk_text(pages, chunk_size=1000, overlap=150)

    if not chunks:
        raise ValueError("No text could be extracted from the PDF.")

    print("Total chunks:", len(chunks))

    print("Generating embeddings...")
    embeddings = []

    for chunk in chunks:
        embedding = generate_embedding(chunk["text"])
        embeddings.append(embedding)

    print("Storing chunks in SQLite...")
    store_chunks(chunks, embeddings, document_id)

    print("Document ingestion completed!")

    return chunks
