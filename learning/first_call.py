import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# Create client
client = Groq()

# Messages - exact same structure as OpenAI!
messages = [
    {
        "role": "system",
        "content": "You are a strict DSA interviewer. Keep answers brief."
    },
    {
        "role": "user",
        "content": "Ask me a medium level DSA interview question."
    }
]

# API call - looks almost identical to OpenAI!
response = client.chat.completions.create(
    model="openai/gpt-oss-120b",   # free & powerful model
    messages=messages,
    max_tokens=300,
    temperature=0.7
)

# Extract reply - exact same as OpenAI!
reply = response.choices[0].message.content
print("LLM Says:", reply)