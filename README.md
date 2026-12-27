# DSA Mock Interviewer Agent

A command-line AI agent that runs a mock data structures and algorithms interview. It asks three questions, gives hints when you ask, scores your answers and ends with a summary.

The agent loop is written from scratch in Python, without an agent framework, to show how tool calling and conversation memory work.

## How it works

1. `main.py` reads your message and passes it to the agent.
2. `agent.py` sends the full conversation and the list of available tools to the model.
3. If the model asks for a tool, the agent runs the matching Python function, adds the result to the conversation and calls the model again.
4. When the model gives a normal reply, the agent shows it to you. The loop stops after 10 steps so that it can't run forever.

| Tool | What it does |
|---|---|
| `get_random_topic` | Picks a DSA topic |
| `get_question` | Gets a question for that topic and difficulty |
| `evaluate_answer` | Scores the answer and returns feedback |
| `give_hint` | Gives a hint without revealing the answer |
| `get_final_summary` | Works out the final score and verdict |

If a call to the model fails, the agent tries once more without tools.

## Tech stack

Python, Groq API (GPT-OSS 120B), python-dotenv

## Run it

You need Python 3.10 or later and a [Groq API key](https://console.groq.com/keys).

```bash
git clone https://github.com/Bhagyashri5713/dsa-mock-interviewer-agent.git
cd dsa-mock-interviewer-agent
pip install -r requirements.txt
```

Copy `.env.example` to `.env`, put your Groq API key in it, then run:

```bash
python main.py
```

During the interview you can type `hint`, `skip`, `history` or `quit`.

## Project structure

```
main.py         Command-line interface
agent.py        Agent loop and conversation memory
tools.py        Tool functions and their schemas
prompts.py      Interviewer system prompt
config.py       Model and interview settings
learning/       Small practice scripts written while learning each concept
```

## Known limitations

- `evaluate_answer` scores by looking for keywords, such as time complexity and data structure names. It doesn't check whether the answer is correct.
- Six topics (Queues, Sliding Window, Binary Search, Heaps, Backtracking and Tries) don't have their own questions yet and use a generic one.
- The conversation is kept in memory only, so it is lost when the program closes.
