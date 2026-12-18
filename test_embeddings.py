
from backend.document_processor.embedding_generator import generate_embedding

text = "Workplace happiness depends on supportive teams."

embedding = generate_embedding(text)

print("Embedding generated successfully!")
print("Vector dimensions:", len(embedding))
print("First 5 values:", embedding[:5])
