
import os
from google import genai
from google.genai import types


# Connect to Gemini
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found!")

client = genai.Client(api_key=api_key)

EMBEDDING_MODEL = "gemini-embedding-001"


def generate_embedding(
    text,
    task_type="RETRIEVAL_DOCUMENT"
):
    """
    Convert text into a numerical vector using Gemini.
    """

    if not text or not text.strip():
        raise ValueError("Text cannot be empty!")

    response = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=text,
        config=types.EmbedContentConfig(
            task_type=task_type
        )
    )

    return response.embeddings[0].values
