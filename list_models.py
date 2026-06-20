import os
from dotenv import load_dotenv
from google import genai

load_dotenv(override=True)
client = genai.Client()
try:
    for m in client.models.list():
        if "gemini-1.5" in m.name:
            print(m.name)
except Exception as e:
    print("API Error:", str(e))
