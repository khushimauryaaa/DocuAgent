
from backend.vector_store.search_engine import search_documents
from backend.rag.answer_generator import generate_answer


# Must match the ID used in test_ingestion.py
document_id = "test_sample_pdf"

question = "What makes Deeksha happy at work?"

print("Searching relevant document content...")

results = search_documents(
    question,
    document_id=document_id,
    top_k=3
)

if not results:
    raise ValueError("No relevant document content found.")

context = "\n\n".join(
    f"[Page {result['page_number']}]\n{result['text']}"
    for result in results
)

print("\nGenerating AI answer...")

answer = generate_answer(question, context)

print("\nDocuAgent Answer:")
print(answer)
