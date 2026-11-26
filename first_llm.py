import os
from google import genai

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

models_to_try = [
    "gemini-3.5-flash-lite",
    "gemini-3.5-flash",
    "gemini-3.6-flash",
    "gemini-3.7-flash",
    "gemini-3.8-flash",
]

for m in models_to_try:
    try:
        response = client.models.generate_content(
            model=m,
            contents="List 3 key lab safety precautions for handling concentrated sulfuric acid in bullet points.",
        )
        print(f"Success with {m}:\n")
        print(response.text)
        break
    except Exception as e:
        print(f"{m} skipped: {e}")