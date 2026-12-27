# agent_loop.py
import os
import json
import random
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq()

# ============================================
# TOOLS — same as Day 4
# ============================================

def get_random_dsa_topic():
    topics = ["Arrays", "Linked Lists", "Stacks", "Queues",
              "Binary Trees", "Graphs", "Dynamic Programming",
              "Recursion", "Hashing", "Two Pointers"]
    return {"topic": random.choice(topics)}

def get_difficulty_level(topic):
    difficulty_map = {
        "Arrays": "Easy", "Hashing": "Easy",
        "Linked Lists": "Medium", "Binary Trees": "Medium",
        "Recursion": "Medium", "Two Pointers": "Medium",
        "Graphs": "Hard", "Dynamic Programming": "Hard"
    }
    return {"topic": topic, "difficulty": difficulty_map.get(topic, "Medium")}

def get_score_feedback(score):
    if score >= 8:
        return {"feedback": "Excellent! You're ready for SDE2 interviews!"}
    elif score >= 5:
        return {"feedback": "Good attempt! Practice a bit more."}
    else:
        return {"feedback": "Keep practicing! Focus on fundamentals."}

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_random_dsa_topic",
            "description": "Gets a random DSA topic for the interview.",
            "parameters": {"type": "object", "properties": {}, "required": []}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_difficulty_level",
            "description": "Gets difficulty level for a given DSA topic.",
            "parameters": {
                "type": "object",
                "properties": {
                    "topic": {"type": "string", "description": "DSA topic name"}
                },
                "required": ["topic"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_score_feedback",
            "description": "Gets feedback based on interview score 1-10.",
            "parameters": {
                "type": "object",
                "properties": {
                    "score": {"type": "integer", "description": "Score between 1-10"}
                },
                "required": ["score"]
            }
        }
    }
]

available_tools = {
    "get_random_dsa_topic": get_random_dsa_topic,
    "get_difficulty_level": get_difficulty_level,
    "get_score_feedback": get_score_feedback
}

# ============================================
# THE AGENT LOOP — The heart of every agent
# ============================================

def run_agent(user_message, conversation_history):
    # Step 1: Add user message to memory
    conversation_history.append({
        "role": "user",
        "content": user_message
    })

    print(f"\n{'='*50}")
    print(f"USER: {user_message}")
    print(f"{'='*50}")

    iteration = 0
    max_iterations = 10   # safety limit

    while iteration < max_iterations:
        iteration += 1

        try:
            # Call LLM with full memory + tools
            response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=conversation_history,
                tools=tools,
                max_tokens=500,
                temperature=0.7
            )
        except Exception as e:
            # LLaMA on Groq sometimes generates malformed tool calls
            # Retry without tools as fallback
            print(f"[Agent] Model error, retrying without tools...")
            response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=conversation_history,
                max_tokens=500,
                temperature=0.7
            )

        message = response.choices[0].message
        finish_reason = response.choices[0].finish_reason

        print(f"\n[Agent] Finish reason: {finish_reason}")

        if finish_reason == "tool_calls":
            print("[Agent] LLM requesting tool calls...")

            conversation_history.append(message)

            for tool_call in message.tool_calls:
                function_name = tool_call.function.name
                function_args = json.loads(tool_call.function.arguments or "{}") or {}

                print(f"[Agent] → Calling tool: {function_name}({function_args})")

                result = available_tools[function_name](**function_args)

                print(f"[Agent] → Tool returned: {result}")

                conversation_history.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(result)
                })

        elif finish_reason == "stop":
            final_reply = message.content

            conversation_history.append({
                "role": "assistant",
                "content": final_reply
            })

            print(f"\n[Agent] Final reply ready!")
            return final_reply

        else:
            print(f"[Agent] Unexpected finish reason: {finish_reason}")
            break

    return "Sorry, I could not complete the request. Please try again."
# ============================================
# MAIN — Interactive loop with the agent
# ============================================

# Initialize memory with system prompt
conversation_history = [
    {
        "role": "system",
        "content": """You are a DSA interview assistant. 
        Always use tools to get information — never answer from your own knowledge.
        Use get_random_dsa_topic to pick topics.
        Use get_difficulty_level to check difficulty.
        Use get_score_feedback to evaluate scores."""
    }
]

print("🤖 DSA Agent ready! Type 'quit' to exit\n")

while True:
    user_input = input("\nYou: ").strip()

    if not user_input:
        continue

    if user_input.lower() == "quit":
        print("Goodbye! 💪")
        break

    # Run the agent
    reply = run_agent(user_input, conversation_history)
    print(f"\n🤖 Agent: {reply}")