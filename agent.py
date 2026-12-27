# agent.py
import json
from groq import Groq
from dotenv import load_dotenv
from tools import TOOL_SCHEMAS, AVAILABLE_TOOLS
from prompts import INTERVIEWER_SYSTEM_PROMPT
from config import MODEL_NAME, MAX_TOKENS, TEMPERATURE, MAX_ITERATIONS, DEBUG

load_dotenv()
client = Groq()


def run_agent(user_message: str, conversation_history: list) -> str:

    conversation_history.append({
        "role": "user",
        "content": user_message
    })

    iteration = 0

    while iteration < MAX_ITERATIONS:
        iteration += 1

        try:
            response = client.chat.completions.create(
                model=MODEL_NAME,
                messages=conversation_history,
                tools=TOOL_SCHEMAS,
                max_tokens=MAX_TOKENS,
                temperature=TEMPERATURE
            )
        except Exception as e:
            if DEBUG:
                print(f"\n[Agent] Model error: {e}, retrying without tools...")
            response = client.chat.completions.create(
                model=MODEL_NAME,
                messages=conversation_history,
                max_tokens=MAX_TOKENS,
                temperature=TEMPERATURE
            )

        message = response.choices[0].message
        finish_reason = response.choices[0].finish_reason

        if finish_reason == "tool_calls":
            conversation_history.append(message)

            for tool_call in message.tool_calls:
                function_name = tool_call.function.name
                function_args = json.loads(tool_call.function.arguments or "{}") or {}

                if DEBUG:
                    print(f"\n  🔧 [{function_name}] called with {function_args}")

                result = AVAILABLE_TOOLS[function_name](**function_args)

                if DEBUG:
                    print(f"  📤 Result: {result}")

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
            return final_reply

        else:
            break

    return "I encountered an issue. Please try again."


def create_interviewer():
    conversation_history = [
        {"role": "system", "content": INTERVIEWER_SYSTEM_PROMPT}
    ]

    def chat(user_message: str) -> str:
        return run_agent(user_message, conversation_history)

    def get_history() -> list:
        return conversation_history

    return chat, get_history