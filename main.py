# main.py
import os
from agent import create_interviewer
from config import SEPARATOR

def print_separator():
    print("\n" + SEPARATOR + "\n")

def print_header():
    print("=" * 60)
    print("       🤖 DSA MOCK INTERVIEWER AGENT")
    print("       Powered by GPT-OSS 120B on Groq")
    print("       Built from scratch — No frameworks used")
    print("=" * 60)
    print("\n📋 Commands during interview:")
    print("   'hint'    → Get a hint (max 2 per question)")
    print("   'skip'    → Skip current question (score = 0)")
    print("   'history' → View conversation so far")
    print("   'quit'    → Exit the interview")

def show_history(get_history):
    history = get_history()
    print("\n📜 CONVERSATION HISTORY:")
    print("─" * 40)
    for msg in history:
        role    = msg["role"] if isinstance(msg, dict) else msg.role
        content = msg.get("content") if isinstance(msg, dict) else msg.content
        if role in ("system", "tool"):
            continue
        content_str = str(content or "")[:120]
        print(f"[{role.upper()}]: {content_str}...")
    print("─" * 40)

def show_final_stats(get_history):
    history = get_history()
    total_msgs = 0
    for m in history:
        role = m["role"] if isinstance(m, dict) else m.role
        if role not in ("system", "tool"):
            total_msgs += 1
    print(f"\n📊 Session Stats:")
    print(f"   Total exchanges   : {total_msgs // 2}")
    print(f"   Messages in memory: {total_msgs}")
    print(f"\n💡 Tip: Run again to practice with different questions!")

def main():
    os.system('cls' if os.name == 'nt' else 'clear')
    print_header()
    print_separator()

    # Create interview session
    chat, get_history = create_interviewer()

    # Opening greeting
    print("⏳ Starting interview...\n")
    opening = chat("Hello, I am ready for my interview.")
    print(f"🎙️  Interviewer: {opening}")

    # Main loop
    while True:
        print_separator()

        try:
            user_input = input("👤 You: ").strip()
        except KeyboardInterrupt:
            print("\n\nInterview interrupted. Goodbye! 💪")
            break

        if not user_input:
            continue

        if user_input.lower() == "quit":
            print("\nExiting interview. Keep practicing! 💪")
            break

        if user_input.lower() == "history":
            show_history(get_history)
            continue

        # Send to agent
        print("\n⏳ Thinking...\n")
        reply = chat(user_input)
        print(f"🎙️  Interviewer: {reply}")

        # Check if interview ended naturally
        end_phrases = [
            "congratulations on completing",
            "interview is now complete",
            "thank you for participating",
            "that concludes our interview"
        ]
        if any(phrase in reply.lower() for phrase in end_phrases):
            show_final_stats(get_history)
            break

    # Always show stats at end
    show_final_stats(get_history)


if __name__ == "__main__":
    main()