import requests
import random

# response_format = {
#     "response_code": 0,
#     "results": [
#         {
#             "type": "multiple",
#             "difficulty": "medium",
#             "category": "Geography",
#             "question": "Where is the &quot;Sonoran Desert&quot; located?",
#             "correct_answer": "North America",
#             "incorrect_answers": ["South America", "Asia", "Africa"],
#             "options": []
#         },
#         {
#             "type": "multiple",
#             "difficulty": "medium",
#             "category": "Geography",
#             "question": "Where is the &quot;Sonoran Desert&quot; located?",
#             "correct_answer": "North America",
#             "incorrect_answers": ["South America", "Asia", "Africa"],
#             "options": []
#         }
#     ],
# }

# Questions:
#    [
#         {
#             "type": "multiple",
#             "difficulty": "medium",
#             "category": "Geography",
#             "question": "Where is the &quot;Sonoran Desert&quot; located?",
#             "correct_answer": "North America",
#             "incorrect_answers": ["South America", "Asia", "Africa"],
#             "options": []
#         },
#         {
#             "type": "multiple",
#             "difficulty": "medium",
#             "category": "Geography",
#             "question": "Where is the &quot;Sonoran Desert&quot; located?",
#             "correct_answer": "North America",
#             "incorrect_answers": ["South America", "Asia", "Africa"],
#             "options": []
#         }
#     ]

url = "https://opentdb.com/api.php?amount=1"

response = requests.get(url)


questions = []
correct_answers = []

def clean_question(question):
    return question.replace("&quot;", "").replace("&#039;", "")


if response.status_code == 200:

    result = response.json()
    questions = result["results"]
    
    for question in questions:
        correct_answers.append(question["correct_answer"])
        incorrect_answers = list(question["incorrect_answers"])
        correct_answer = question["correct_answer"]
        
        options = [correct_answer] + incorrect_answers
        random.shuffle(options)

        # adding options to the question dict
        question["options"] = options


score = 0

for question in questions:
    select = ["A", "B", "C", "D"]
    question_text = clean_question(question["question"])
    print(question_text)

    for index, option in enumerate(question["options"]):
        print(f"{select[index]}. {option}")

    selection = input("Answer (A, B, C, D): ").upper()

    try:
        answer = question["options"][select.index(selection)]
    except ValueError:
        print("Invalid selection.")
        continue

    if answer == question["correct_answer"]:
        print("Correct answer!")
        score += 1
    else:
        print("Wrong answer")

print(f"\nYour final score: {score}/{len(questions)}")

print("correct answer")
print("-------------------------------")

for answer in correct_answers:
    print(answer)



