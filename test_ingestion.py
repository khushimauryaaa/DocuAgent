
from backend.document_processor.pdf_loader import extract_text_from_pdf
from backend.document_processor.text_chunker import chunk_text
from backend.document_processor.embedding_generator import generate_embedding
from backend.vector_store.sqlite_store import store_chunks


# Unique identifier for this test document
document_id = "test_sample_pdf"

# Step 1: Load PDF
pdf_path = "data/docs/sample.pdf"

print("Loading PDF...")
pages = extract_text_from_pdf(pdf_path)

# Step 2: Create text chunks
print("Creating text chunks...")
chunks = chunk_text(pages, chunk_size=1000, overlap=150)

if not chunks:
    raise ValueError("No text could be extracted from the PDF.")

print("Total chunks:", len(chunks))

# Step 3: Generate embeddings
print("Generating embeddings...")

embeddings = []

for chunk in chunks:
    embedding = generate_embedding(chunk["text"])
    embeddings.append(embedding)

print("Embeddings generated:", len(embeddings))

# Step 4: Store chunks in SQLite
print("Storing chunks in SQLite...")

store_chunks(
    chunks,
    embeddings,
    document_id=document_id
)

print("\nDocument ingestion completed successfully!")
