# tools_demo.py
import os
import json
import random
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq()

# ============================================
# STEP 1: Define your actual Python functions
# ============================================

def get_random_dsa_topic():
    """Returns a random DSA topic for the interview"""
    topics = [
        "Arrays", "Linked Lists", "Stacks", "Queues",
        "Binary Trees", "Binary Search Trees", "Graphs",
        "Dynamic Programming", "Recursion", "Sorting Algorithms",
        "Hashing", "Two Pointers", "Sliding Window"
    ]
    topic = random.choice(topics)
    return {"topic": topic}

def get_difficulty_level(topic):
    """Returns appropriate difficulty for a given topic"""
    difficulty_map = {
        "Arrays": "Easy",
        "Dynamic Programming": "Hard",
        "Graphs": "Hard",
        "Linked Lists": "Medium",
        "Binary Trees": "Medium",
        "Hashing": "Easy",
        "Recursion": "Medium"
    }
    level = difficulty_map.get(topic, "Medium")
    return {"topic": topic, "difficulty": level}

def get_score_feedback(score):
    """Returns feedback based on interview score"""
    if score >= 8:
        return {"feedback": "Excellent! You're ready for SDE2 interviews!"}
    elif score >= 5:
        return {"feedback": "Good attempt! Practice a bit more."}
    else:
        return {"feedback": "Keep practicing! Focus on fundamentals."}

# ============================================
# STEP 2: Tool schemas — ALL 3 tools defined here
# ============================================

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_random_dsa_topic",
            "description": "Gets a random DSA topic for the interview question.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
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
                    "topic": {
                        "type": "string",
                        "description": "The DSA topic name e.g. Arrays, Graphs"
                    }
                },
                "required": ["topic"]
            }
        }
    },
    # ✅ get_score_feedback properly added inside tools list
    {
        "type": "function",
        "function": {
            "name": "get_score_feedback",
            "description": "Gets feedback message based on interview score 1-10. Call this when evaluating a candidate's score.",
            "parameters": {
                "type": "object",
                "properties": {
                    "score": {
                        "type": "integer",
                        "description": "Score between 1 to 10"
                    }
                },
                "required": ["score"]
            }
        }
    }
]

# ============================================
# STEP 3: Map function names to actual functions
# ============================================

available_tools = {
    "get_random_dsa_topic": get_random_dsa_topic,
    "get_difficulty_level": get_difficulty_level,
    "get_score_feedback": get_score_feedback    # ✅ registered here
}

# ============================================
# STEP 4: Messages — ONE clear user message
# ============================================

messages = [
    {
        "role": "system",
        "content": "You are a DSA interviewer. Always use tools — never answer from your own knowledge."
    },
    {
        "role": "user",
        "content": "I scored 9 out of 10 in my interview. Give me feedback."
        # ← This should trigger get_score_feedback tool
    }
]

print("📤 Sending request to LLM...\n")

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=messages,
    tools=tools,
    max_tokens=400,
    temperature=0.7
)

message = response.choices[0].message
print(f"Stop reason: {response.choices[0].finish_reason}")

if response.choices[0].finish_reason == "tool_calls":
    print("\n🔧 LLM wants to call a tool!\n")

    tool_calls = message.tool_calls

    messages.append(message)

    for tool_call in tool_calls:
        function_name = tool_call.function.name
        function_args = json.loads(tool_call.function.arguments or "{}") or {}

        print(f"Tool requested : {function_name}")
        print(f"With arguments : {function_args}")

        result = available_tools[function_name](**function_args)
        print(f"Tool result    : {result}\n")

        # ✅ Tool results go AFTER assistant message
        messages.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": json.dumps(result)
        })

    #messages.append(message)

    final_response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        max_tokens=400,
        temperature=0.7
    )

    final_reply = final_response.choices[0].message.content
    print(f"🤖 Final reply: {final_reply}")

else:
    print(f"🤖 Reply: {message.content}")