
import os
from google import genai

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("API key not found!")
else:
    try:
        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents="Introduce yourself in one short sentence."
        )

        print("Gemini API connected successfully!")
        print("Gemini response:", response.text)

    except Exception as e:
        print("Gemini API test failed:")
        print(e)
