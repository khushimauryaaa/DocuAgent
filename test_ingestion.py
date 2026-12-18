
from backend.document_processor.pdf_loader import extract_text_from_pdf
from backend.document_processor.text_chunker import chunk_text
from backend.document_processor.embedding_generator import generate_embedding
from backend.vector_store.sqlite_store import store_chunks


# Step 1: Load PDF
pdf_path = "data/docs/sample.pdf"

print("Loading PDF...")
pages = extract_text_from_pdf(pdf_path)

# Step 2: Create text chunks
print("Creating text chunks...")
chunks = chunk_text(pages, chunk_size=1000, overlap=150)

print("Total chunks:", len(chunks))

# Step 3: Generate embeddings
print("Generating embeddings...")

embeddings = []

for chunk in chunks:
    embedding = generate_embedding(chunk["text"])
    embeddings.append(embedding)

print("Embeddings generated:", len(embeddings))

# Step 4: Store in ChromaDB
print("Storing chunks in ChromaDB...")

store_chunks(chunks, embeddings)

print("\nDocument ingestion completed successfully!")
