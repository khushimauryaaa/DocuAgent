
from pathlib import Path
from pypdf import PdfReader
import pypdfium2 as pdfium
import pytesseract
from PIL import Image
from io import BytesIO


# Tesseract OCR installation path
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def extract_text_from_pdf(pdf_path):
    """
    Extract text from both normal and scanned PDF documents.
    """

    file_path = Path(pdf_path)

    if not file_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    if file_path.suffix.lower() != ".pdf":
        raise ValueError("Please provide a PDF file.")

    reader = PdfReader(str(file_path))
    extracted_pages = []

    for page_number, page in enumerate(reader.pages, start=1):

        # First try extracting normal PDF text
        text = page.extract_text() or ""
        extraction_method = "PyPDF"

        # If text is missing, use OCR
        if len(text.strip()) < 20:

            pdf_document = pdfium.PdfDocument(str(file_path))
            pdf_page = pdf_document[page_number - 1]

            # Render PDF page as an image
            bitmap = pdf_page.render(scale=2)
            image = bitmap.to_pil()

            # Extract text using Tesseract
            text = pytesseract.image_to_string(
                image,
                lang="eng"
            )

            extraction_method = "OCR"

            pdf_document.close()

        extracted_pages.append({
            "page_number": page_number,
            "text": text,
            "method": extraction_method
        })

    return extracted_pages
