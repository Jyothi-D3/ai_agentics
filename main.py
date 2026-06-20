import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")
if not API_KEY:
    raise ValueError("OPENROUTER_API_KEY not found in .env")

PROMPT = "What is the capital of France? Answer in one sentence."
MODEL = "openai/gpt-3.5-turbo"

response = requests.post(
    "https://openrouter.ai/api/v1/chat/completions",
    headers={
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    },
    json={
        "model": MODEL,
        "messages": [{"role": "user", "content": PROMPT}],
    },
    timeout=30,
)

if response.status_code != 200:
    print(f"Error {response.status_code}: {response.text}")
else:
    data = response.json()
    print(data["choices"][0]["message"]["content"])
