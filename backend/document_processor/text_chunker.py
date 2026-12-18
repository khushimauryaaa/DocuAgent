
def chunk_text(pages, chunk_size=1000, overlap=150):
    """
    Divide extracted PDF text into smaller chunks.
    Preserve page numbers and chunk metadata.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Overlap must be smaller than chunk size")

    chunks = []
    chunk_id = 1

    for page in pages:
        text = page["text"].strip()
        page_number = page["page_number"]

        if not text:
            continue

        start = 0

        while start < len(text):
            end = min(start + chunk_size, len(text))

            # Avoid cutting words in the middle
            if end < len(text):
                boundary = text.rfind(" ", start, end)
                if boundary > start:
                    end = boundary

            chunk = text[start:end].strip()

            if chunk:
                chunks.append({
                    "chunk_id": chunk_id,
                    "page_number": page_number,
                    "text": chunk
                })
                chunk_id += 1

            if end >= len(text):
                break

            start = max(start + 1, end - overlap)

    return chunks
