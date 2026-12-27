# tools.py
import random

# ============================================
# TOOL FUNCTIONS
# ============================================

def get_random_topic(difficulty: str = "mixed") -> dict:
    """Returns a random DSA topic based on difficulty"""
    
    easy_topics   = ["Arrays", "Strings", "Hashing", "Stacks", "Queues"]
    medium_topics = ["Linked Lists", "Binary Trees", "Two Pointers", 
                     "Sliding Window", "Binary Search", "Recursion"]
    hard_topics   = ["Graphs", "Dynamic Programming", "Heaps", 
                     "Backtracking", "Tries"]
    
    if difficulty == "easy":
        topic = random.choice(easy_topics)
    elif difficulty == "hard":
        topic = random.choice(hard_topics)
    elif difficulty == "medium":
        topic = random.choice(medium_topics)
    else:
        # mixed — pick from all
        all_topics = easy_topics + medium_topics + hard_topics
        topic = random.choice(all_topics)
    
    return {"topic": topic}


def get_question(topic: str, difficulty: str = "medium") -> dict:
    """Returns a DSA interview question for a given topic"""
    
    questions = {
        "Arrays": {
            "easy":   "Find the maximum element in an array. What is the time complexity?",
            "medium": "Given an array, find two numbers that add up to a target sum. Explain your approach and complexity.",
            "hard":   "Given an array of integers, find the length of the longest subarray with equal number of 0s and 1s."
        },
        "Strings": {
            "easy":   "Check if a given string is a palindrome.",
            "medium": "Find the longest substring without repeating characters.",
            "hard":   "Given a string, find the minimum window substring that contains all characters of another string."
        },
        "Linked Lists": {
            "easy":   "Reverse a singly linked list. Walk me through your approach.",
            "medium": "Detect if a linked list has a cycle. What data structure would you use?",
            "hard":   "Merge K sorted linked lists. What is your approach and complexity?"
        },
        "Binary Trees": {
            "easy":   "Find the maximum depth of a binary tree.",
            "medium": "Do a level-order traversal of a binary tree. Which data structure helps here?",
            "hard":   "Find the lowest common ancestor of two nodes in a binary tree."
        },
        "Dynamic Programming": {
            "easy":   "Find the nth Fibonacci number using dynamic programming.",
            "medium": "Given a set of coins and a target amount, find the minimum number of coins needed.",
            "hard":   "Find the longest common subsequence of two strings."
        },
        "Graphs": {
            "easy":   "What is the difference between BFS and DFS? When would you use each?",
            "medium": "Detect a cycle in a directed graph.",
            "hard":   "Find the shortest path between two nodes in a weighted graph."
        },
        "Hashing": {
            "easy":   "Find the first non-repeating character in a string using hashing.",
            "medium": "Given an array, find all pairs with a given sum using a hash map.",
            "hard":   "Design a data structure that supports insert, delete, and getRandom in O(1)."
        },
        "Recursion": {
            "easy":   "Write a recursive function to calculate factorial of n.",
            "medium": "Solve the Tower of Hanoi problem and explain the recursion.",
            "hard":   "Generate all permutations of a string using recursion."
        },
        "Two Pointers": {
            "easy":   "Check if an array is sorted using two pointers.",
            "medium": "Find a triplet in an array that sums to zero using two pointers.",
            "hard":   "Given a sorted matrix, find if a target value exists using two pointers."
        },
        "Stacks": {
            "easy":   "Check if parentheses in a string are balanced using a stack.",
            "medium": "Implement a min-stack that supports push, pop, and getMin in O(1).",
            "hard":   "Find the largest rectangle in a histogram using a stack."
        }
    }
    
    # Get question for topic, fallback to generic
    topic_questions = questions.get(topic, {
        "easy":   f"Explain the basic concept of {topic} with an example.",
        "medium": f"Solve a medium difficulty problem using {topic}.",
        "hard":   f"Solve a complex problem using {topic} with optimal complexity."
    })
    
    question = topic_questions.get(difficulty, topic_questions["medium"])
    
    return {
        "topic": topic,
        "difficulty": difficulty,
        "question": question
    }


def evaluate_answer(question: str, user_answer: str, topic: str) -> dict:
    """
    Evaluates the candidate's answer.
    Returns score and detailed feedback.
    Note: In a real agent the LLM evaluates this itself.
    This tool provides the evaluation framework.
    """
    
    # Check if answer has key components
    answer_lower = user_answer.lower()
    
    score = 5  # base score
    feedback_points = []
    
    # Check for complexity analysis
    if any(word in answer_lower for word in ["o(n)", "o(1)", "o(log", "time complexity", "space complexity"]):
        score += 2
        feedback_points.append("✅ Good — mentioned complexity analysis")
    else:
        feedback_points.append("⚠️  Missing — should mention time/space complexity")
    
    # Check for approach explanation
    if any(word in answer_lower for word in ["approach", "first", "then", "step", "iterate", "loop", "recurse"]):
        score += 1
        feedback_points.append("✅ Good — explained approach clearly")
    else:
        feedback_points.append("⚠️  Could improve — explain your approach step by step")
    
    # Check for data structure mention
    if any(word in answer_lower for word in ["array", "hash", "stack", "queue", "tree", "pointer", "map", "set"]):
        score += 1
        feedback_points.append("✅ Good — mentioned relevant data structure")
    else:
        feedback_points.append("⚠️  Could improve — mention which data structures you'd use")
    
    # Cap score at 10
    score = min(score, 10)
    
    return {
        "score": score,
        "max_score": 10,
        "feedback_points": feedback_points,
        "evaluation_complete": True
    }


def give_hint(topic: str, question: str) -> dict:
    """Gives a hint without revealing the full answer"""
    
    hints = {
        "Arrays":             "Think about traversing the array once. Can you solve it in O(n)?",
        "Strings":            "Consider using a hash map to track character frequencies.",
        "Linked Lists":       "Think about using two pointers — slow and fast pointer technique.",
        "Binary Trees":       "Think recursively — what does the base case look like?",
        "Dynamic Programming":"Break it into subproblems. What's the recurrence relation?",
        "Graphs":             "Think about which traversal — BFS or DFS — fits this problem better.",
        "Hashing":            "A hash map gives O(1) lookup — how can that help here?",
        "Recursion":          "Define the base case first, then the recursive case.",
        "Two Pointers":       "Place one pointer at start, one at end — move them based on condition.",
        "Stacks":             "Think about what property of a stack (LIFO) is useful here."
    }
    
    hint = hints.get(topic, "Break the problem into smaller subproblems and think about the data structure that best fits.")
    
    return {"hint": hint, "topic": topic}


def get_final_summary(scores: list, topics_covered: list) -> dict:
    """Generates final interview performance summary"""
    
    if not scores:
        return {"error": "No scores available"}
    
    total = sum(scores)
    average = total / len(scores)
    max_possible = len(scores) * 10
    percentage = (total / max_possible) * 100
    
    if average >= 8:
        verdict = "STRONG HIRE ✅"
        message = "Excellent performance! You demonstrated strong DSA fundamentals."
    elif average >= 6:
        verdict = "HIRE ✅"
        message = "Good performance! A few areas to polish but overall solid."
    elif average >= 4:
        verdict = "BORDERLINE ⚠️"
        message = "Some good moments but needs more practice on fundamentals."
    else:
        verdict = "NOT READY YET ❌"
        message = "Keep practicing! Focus on fundamentals before the next interview."
    
    return {
        "total_score": total,
        "max_possible": max_possible,
        "average": round(average, 1),
        "percentage": round(percentage, 1),
        "verdict": verdict,
        "message": message,
        "topics_covered": topics_covered,
        "individual_scores": scores
    }


# ============================================
# TOOL SCHEMAS — Descriptions for LLM
# ============================================

TOOL_SCHEMAS = [
    {
        "type": "function",
        "function": {
            "name": "get_random_topic",
            "description": "Gets a random DSA topic. Call this at the start of each new question.",
            "parameters": {
                "type": "object",
                "properties": {
                    "difficulty": {
                        "type": "string",
                        "enum": ["easy", "medium", "hard", "mixed"],
                        "description": "Difficulty level based on candidate experience"
                    }
                },
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_question",
            "description": "Gets the actual interview question for a topic. Call after get_random_topic.",
            "parameters": {
                "type": "object",
                "properties": {
                    "topic": {
                        "type": "string",
                        "description": "DSA topic from get_random_topic result"
                    },
                    "difficulty": {
                        "type": "string",
                        "enum": ["easy", "medium", "hard"],
                        "description": "Difficulty level"
                    }
                },
                "required": ["topic"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "evaluate_answer",
            "description": "Evaluates candidate's answer and gives score. Call when candidate submits an answer.",
            "parameters": {
                "type": "object",
                "properties": {
                    "question": {
                        "type": "string",
                        "description": "The question that was asked"
                    },
                    "user_answer": {
                        "type": "string",
                        "description": "The candidate's answer"
                    },
                    "topic": {
                        "type": "string",
                        "description": "The DSA topic of the question"
                    }
                },
                "required": ["question", "user_answer", "topic"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "give_hint",
            "description": "Gives a hint. Call ONLY when candidate explicitly asks for hint or help.",
            "parameters": {
                "type": "object",
                "properties": {
                    "topic": {
                        "type": "string",
                        "description": "Current question topic"
                    },
                    "question": {
                        "type": "string",
                        "description": "Current question being asked"
                    }
                },
                "required": ["topic", "question"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_final_summary",
            "description": "Generates final interview report. Call after all 3 questions are done.",
            "parameters": {
                "type": "object",
                "properties": {
                    "scores": {
                        "type": "array",
                        "items": {"type": "integer"},
                        "description": "List of scores from each question e.g [7, 8, 6]"
                    },
                    "topics_covered": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "List of topics covered e.g ['Arrays', 'Trees', 'DP']"
                    }
                },
                "required": ["scores", "topics_covered"]
            }
        }
    }
]


# ============================================
# TOOL REGISTRY — Maps name to function
# ============================================

AVAILABLE_TOOLS = {
    "get_random_topic": get_random_topic,
    "get_question": get_question,
    "evaluate_answer": evaluate_answer,
    "give_hint": give_hint,
    "get_final_summary": get_final_summary
}