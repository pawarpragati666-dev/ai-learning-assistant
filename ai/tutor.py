import random

def get_ai_response(user_message, context="general"):
    """
    Simulated AI Tutor response based on keywords and context.
    (Gemini API integration removed as per user request)
    """
    message = user_message.lower()
    
    # Database of responses
    responses = {
        "greeting": [
            "Hello! I'm your AI Tutor. What can I help you learn today?",
            "Hi there! Ready to code? Ask me anything.",
            "Greetings! Dealing with a bug or need a concept explained?"
        ],
        "python": {
            "list": "A list in Python is an ordered, mutable collection. You can change its content. Example: `my_list = [1, 2, 3]`.",
            "tuple": "A tuple is like a list, but immutable (unchangeable). Use parentheses: `my_tuple = (1, 2, 3)`.",
            "loop": "Loops let you repeat code. `for` loops iterate over sequences, while `while` loops run as long as a condition is true.",
            "function": "Functions are reusable blocks of code defined with `def`. They keep your code organized and DRY (Don't Repeat Yourself)."
        },
        "sql": {
            "select": "SELECT is used to fetch data from a database. `SELECT * FROM table` gets everything.",
            "join": "JOINs combine rows from two or more tables based on a related column.",
            "primary key": "A Primary Key uniquely identifies each record in a table. It cannot be NULL."
        },
        "dsa": {
            "stack": "A Stack follows LIFO (Last In, First Out). Think of a stack of plates.",
            "queue": "A Queue follows FIFO (First In, First Out). Think of a line at a store.",
            "big o": "Big O notation describes the performance of an algorithm. O(1) is constant time, O(n) grows linearly."
        },
        "default": [
            "That's an interesting question. Could you rephrase it or be more specific?",
            "I'm focusing on Python, SQL, and DSA right now. Ask me about those!",
            "I'm not sure about that, but keep exploring! Try asking about 'loops' or 'arrays'."
        ]
    }
    
    # Check for greetings
    if any(word in message for word in ["hi", "hello", "hey"]):
        return random.choice(responses["greeting"])
        
    # Topic specific checks
    if "python" in message or context == "Python":
        for keyword, response in responses["python"].items():
            if keyword in message:
                return response
                
    if "sql" in message or context == "SQL":
        for keyword, response in responses["sql"].items():
            if keyword in message:
                return response
                
    if "dsa" in message or "algorithm" in message or context == "DSA":
        for keyword, response in responses["dsa"].items():
            if keyword in message:
                return response

    # General semantic search (simulated)
    # Check all dictionaries if no specific context matched
    for topic, topic_responses in responses.items():
        if isinstance(topic_responses, dict):
            for keyword, response in topic_responses.items():
                if keyword in message:
                    return f"[{topic.upper()}] {response}"

    return random.choice(responses["default"])
