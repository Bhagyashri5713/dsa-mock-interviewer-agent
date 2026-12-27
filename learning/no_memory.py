import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq()

def ask_llm(user_question):
    messages = [
        {"role": "system", "content": "You are a DSA interviewer."},
        {"role": "user", "content": user_question}  # only current question, no history!
    ]
    
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        max_tokens=200,
        temperature=0.7
    )
    return response.choices[0].message.content

# Simulate a conversation
print("Q1:", ask_llm("Ask me a DSA question"))
print("Q2:", ask_llm("Give me a hint"))       # LLM has NO idea what question was asked!
print("Q3:", ask_llm("Now evaluate my answer: I'll use a hashmap"))
