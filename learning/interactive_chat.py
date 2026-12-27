import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq()

def create_chat(system_prompt):
    history = [
        {"role": "system", "content": system_prompt}
    ]
    
    def chat(user_message):
        history.append({"role": "user", "content": user_message})
        
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=history,
            max_tokens=400,
            temperature=0.7
        )
        
        reply = response.choices[0].message.content
        history.append({"role": "assistant", "content": reply})
        return reply
    
    def get_history():       # ← new function to expose history
        return history
    
    return chat, get_history  # ← return BOTH functions

# Notice we now unpack TWO things
dsa_tutor, get_history = create_chat("You are a helpful DSA tutor. Keep answers short and clear.")

print("🤖 DSA Tutor ready! Type 'quit' to exit\n")

while True:
    user_input = input("You: ").strip()
    
    if not user_input:
        continue
        
    if user_input.lower() == "quit":
        print("Goodbye! Keep practicing DSA 💪")
        break

    if user_input.lower() == "history":
        history = get_history()           # ← call the function to get history
        print("\n--- CONVERSATION HISTORY ---")
        for msg in history:
            print(f"[{msg['role'].upper()}]: {msg['content'][:80]}")
        print("----------------------------\n")
        continue
    
    reply = dsa_tutor(user_input)
    print(f"\n🤖 Tutor: {reply}\n")

# After loop ends — print stats
history = get_history()
print(f"\nTotal messages in history: {len(history)}")
print(f"Approximate tokens used: {len(str(history)) // 4}")