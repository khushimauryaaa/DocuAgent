
from backend.vector_store.search_engine import search_documents

query = "What makes Deeksha happy at work?"

print("Searching documents...")
results = search_documents(query, top_k=3)

print("\nSearch Results:")

for result in results:
    print("\n------------------------")
    print("Page:", result["page_number"])
    print("Similarity:", round(result["similarity"], 4))
    print("Content:", result["text"])
