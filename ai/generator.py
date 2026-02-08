import random

def generate_quiz(subject, level="Beginner"):
    """
    Simulated AI quiz generation by selecting random questions from a hardcoded pool.
    (Gemini API integration removed as per user request)
    """
    
    question_pool = {
        "Python": [
            {"question": "What is the output of print(2 ** 3)?", "options": ["A) 6", "B) 8", "C) 9"], "correct": 1},
            {"question": "Which keyword is used to define a function?", "options": ["A) func", "B) define", "C) def"], "correct": 2},
            {"question": "What data type is the result of 5 / 2?", "options": ["A) int", "B) float", "C) decimal"], "correct": 1},
            {"question": "How do you start a comment in Python?", "options": ["A) //", "B) #", "C) <!--"], "correct": 1},
            {"question": "Which of these is NOT a valid variable name?", "options": ["A) my_var", "B) 2var", "C) _var"], "correct": 1},
            {"question": "What is len('hello')?", "options": ["A) 4", "B) 5", "C) 6"], "correct": 1},
        ],
        "SQL": [
            {"question": "Which command removes all rows from a table?", "options": ["A) DELETE", "B) DROP", "C) TRUNCATE"], "correct": 2},
            {"question": "What keyword is used to sort results?", "options": ["A) SORT BY", "B) ORDER BY", "C) GROUP BY"], "correct": 1},
            {"question": "Which function returns the number of rows?", "options": ["A) COUNT()", "B) SUM()", "C) NUM()"], "correct": 0},
            {"question": "How to select all columns from a table named 'Users'?", "options": ["A) SELECT all FROM Users", "B) SELECT * FROM Users", "C) SELECT Users"], "correct": 1},
        ],
        "DSA": [
            {"question": "What is the time complexity of accessing an array element?", "options": ["A) O(1)", "B) O(n)", "C) O(log n)"], "correct": 0},
            {"question": "Which sorting algorithm is generally fastest?", "options": ["A) Bubble Sort", "B) Quick Sort", "C) Insertion Sort"], "correct": 1},
            {"question": "A Queue follows which principle?", "options": ["A) LIFO", "B) FIFO", "C) FILO"], "correct": 1},
            {"question": "Which data structure uses keys and values?", "options": ["A) Array", "B) Linked List", "C) Hash Map"], "correct": 2},
        ]
    }
    
    # Get questions for subject (default to Python if not found)
    subject_questions = question_pool.get(subject, question_pool["Python"])
    
    # Randomly select 3 unique questions
    num_questions = min(3, len(subject_questions))
    selected_questions = random.sample(subject_questions, num_questions)
    
    return selected_questions
