
from backend.vector_store.search_engine import search_documents


# Must match the document ID used in test_ingestion.py
document_id = "test_sample_pdf"

query = "What makes Deeksha happy at work?"

print("Searching documents...")

results = search_documents(
    query,
    document_id=document_id,
    top_k=3
)

print("\nSearch Results:")

if not results:
    print("No relevant results found.")

for result in results:
    print("\n------------------------")
    print("Page:", result["page_number"])
    print("Similarity:", round(result["similarity"], 4))
    print("Content:", result["text"])
