
from backend.document_processor.pdf_loader import extract_text_from_pdf
from backend.document_processor.text_chunker import chunk_text

# Extract PDF text
pages = extract_text_from_pdf("data/docs/sample.pdf")

# Divide text into chunks
chunks = chunk_text(pages, chunk_size=1000, overlap=150)

print("Text chunking successful!")
print("Total pages:", len(pages))
print("Total chunks:", len(chunks))

for chunk in chunks:
    print("\n--------------------------")
    print("Chunk ID:", chunk["chunk_id"])
    print("Page:", chunk["page_number"])
    print("Text:", chunk["text"][:200])
