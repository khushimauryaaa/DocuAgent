# DocuAgent – Document Q&A using RAG and OCR

DocuAgent is a Python-based document question-answering application that allows users to upload PDF files and ask questions based on their content.

It uses Retrieval-Augmented Generation (RAG) to retrieve relevant document passages and generate context-grounded answers using Google's Gemini API.

## Features

- PDF text extraction using PyPDF.
- OCR support for scanned PDFs using pypdfium2 and Tesseract OCR.
- Text chunking with overlapping segments.
- Semantic embeddings using Google's Gemini API.
- Cosine similarity-based document retrieval.
- Context-grounded AI answer generation.
- Source-page references in generated answers.
- Streamlit-based chat interface.

## Tech Stack

- **Language:** Python
- **LLM & Embeddings:** Google Gemini API
- **Frontend:** Streamlit
- **Storage:** SQLite
- **PDF Processing:** pypdf, pypdfium2
- **OCR:** Tesseract OCR

## Project Structure

```text
docuagent/
├── backend/
│   ├── document_processor/
│   ├── vector_store/
│   ├── rag/
│   └── ingestion.py
├── frontend/
│   └── app.py
├── data/
├── requirements.txt
└── README.md
```

## Setup Instructions

1. Clone this repository:

   ```bash
   git clone YOUR_REPOSITORY_URL
   cd docuagent
   ```

2. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

3. Activate the environment on Windows:

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

4. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

5. Set your Gemini API key:

   ```powershell
   $env:GEMINI_API_KEY="YOUR_GEMINI_API_KEY"
   ```

6. Launch the application:

   ```bash
   streamlit run frontend/app.py
   ```

## Usage

1. Launch the application.
2. Upload a PDF document.
3. Wait for document processing.
4. Ask questions about the uploaded document.
5. Review the generated answer and source-page references.

## Security

Store your Gemini API key in an environment variable. Never commit API keys, credentials, or private documents to GitHub.

## Project Status

Core PDF ingestion, OCR, semantic retrieval, and RAG-based question answering are implemented. Further improvements are planned.