import os
from pathlib import Path
from dotenv import load_dotenv
from sarvamai import SarvamAI

load_dotenv(Path(__file__).parent / ".env")

api_key = os.getenv("SARVAM_API_KEY")

if not api_key:
    raise ValueError("API key not found. Check your .env file.")

client = SarvamAI(api_subscription_key=api_key)

response = client.chat.completions(
    model="sarvam-105b-conversations",
    messages=[
        {"role": "user", "content": "What is the capital of India?"}
    ],
)
print(response.choices[0].message.content)
# → "The capital of India is New Delhi."
