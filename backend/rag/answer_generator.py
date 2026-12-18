from google import genai
import os


# Connect to Gemini
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found!")

client = genai.Client(api_key=api_key)


def generate_answer(question, context):
    """
    Generate an answer using the retrieved document context.
    """

    prompt = f"""
    You are DocuAgent, an intelligent document assistant.

    Answer the user's question using ONLY the information
    provided in the document context.

    If the answer is not available in the context,
    clearly say that the document does not contain this information.

    Document Context:
    {context}

    User Question:
    {question}

    Provide a clear and helpful answer.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text