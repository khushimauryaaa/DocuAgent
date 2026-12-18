from backend.vector_store.search_engine import search_documents
from backend.rag.answer_generator import generate_answer


question = "What makes Deeksha happy at work?"

print("Searching relevant document content...")

results = search_documents(question, top_k=3)

context = "\n\n".join(
    result["text"] for result in results
)

print("\nGenerating AI answer...")

answer = generate_answer(question, context)

print("\nDocuAgent Answer:")
print(answer)