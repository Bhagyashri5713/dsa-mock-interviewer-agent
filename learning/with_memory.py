# with_memory.py
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq()

# ✅ GOOD APPROACH - one list that keeps growing
conversation_history = [
    {
        "role": "system",
        "content": "You are a helpful DSA tutor. Keep answers concise."
    }
]

def chat(user_message):
    # Step 1: Add user message to history
    conversation_history.append({
        "role": "user",
        "content": user_message
    })
    
    # Step 2: Send FULL history to LLM
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=conversation_history,   # ← entire history every time
        max_tokens=300,
        temperature=0.7
    )
    
    # Step 3: Extract reply
    reply = response.choices[0].message.content
    
    # Step 4: Add LLM reply to history too! (very important)
    conversation_history.append({
        "role": "assistant",
        "content": reply
    })
    
    return reply

# Test it
print("Bot:", chat("What is a stack?"))
print()
print("Bot:", chat("Give me a real world example of it"))   # remembers stack!
print()
print("Bot:", chat("What is its time complexity?"))         # still remembers!
print()

# Let's SEE what the history looks like
print("\n--- CONVERSATION HISTORY ---")
for msg in conversation_history:
    print(f"[{msg['role'].upper()}]: {msg['content'][:80]}...")