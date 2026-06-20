import os
from dotenv import load_dotenv
from google import genai

load_dotenv(override=True)
api_key = os.environ.get("GEMINI_API_KEY")
print(f"Loaded API Key: {api_key[:5]}...{api_key[-5:]}" if api_key else "NO KEY")

client = genai.Client()
try:
    response = client.models.generate_content(
        model='gemini-1.5-flash',
        contents='Hola',
    )
    print("Success:", response.text)
except Exception as e:
    print("API Error:", str(e))
