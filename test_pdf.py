
from backend.document_processor.pdf_loader import extract_text_from_pdf

pdf_path = "data/docs/sample.pdf"

pages = extract_text_from_pdf(pdf_path)

print("PDF processed successfully!")
print("Total pages:", len(pages))

for page in pages:
    print(f"\n--- Page {page['page_number']} ---")
    print(page["text"][:500])
