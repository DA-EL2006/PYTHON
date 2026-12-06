#-------------------------------
# AUTHOR: KAYODE DAVID ODUNAYO
#-------------------------------


import random


quiz_questions = [
    
    {
    "question" : " 1. What will the expression f{2 + 3 =} evaluate to in Python 3.8 and above?",
    "options" : {
        "A" : "2 + 3 = 5",
        "B" : "5",
        "C" : "SyntaxError",
        "D" : "2 + 3 = 2 + 3"
    },
    "correct_option" : "A"
    },
    {
        "question" : " 2. Which of the following statements is true regarding newline characters and string handling in Python?",
    "options" : {
        "A" : "len('\n') returns 2",
        "B" : "In Windows text mode, Python translates \n to \r\n on write and \r\n to \n on read.",
        "C" : "A raw string like r'hello\nworld' treats \n as a line break.",
        "D" : "Triple-quoted strings cannot contain newline characters."
    },
    "correct_option" : "B"
    },
    {
    "question" : "3. What will be the output of the following code snippet? lst = [1, 2, 3] \n res = lst.append(4) \n print(res, lst)",
    "options" : {
        "A" : "None [1, 2, 3, 4]",
        "B" : "[1, 2, 3, 4] [1, 2, 3, 4]",
        "C" : "4 [1, 2, 3, 4]",
        "D" : "AttributeError"
    },
    "correct_option" : "A"
    },
    {
        "question" : " 4. What will the following list comprehension evaluate to? \n [x**2 for x in range(5) if x % 2 == 0]",
        "options" : {
            "A" : "[0, 1, 4, 9, 16]",
            "B" : "[1, 9]",
            "C" : "[0, 2, 4]",
            "D" : "[0, 4, 16]"
        },
        "correct_option" : "D"
        }, 
    {
    "question" : " 5. When does the else block associated with a for loop execute in Python?",
    "options" : {
        "A" : "Only if the loop encounters a break statement.",
        "B" : "On every single iteration of the loop.",
        "C" : "After the loop finishes normally without hitting a break statement.",
        "D" : "Never; else is invalid syntax on loops."
    },
    "correct_option" : "C"
    }, 
    {
    "question" : " 6. What is the output of the following while loop snippet? \n x = 3 \n while x > 0: \n print(x, end="" \n x -= 1 \n else: \n print('Done!'))",
    "options" : {
        "A" : "3 2 1",
        "B" : "2 1 0 Done!",
        "C" : "3 2 1 0 Done!",
        "D" : "3 2 1 Done!"
    },
    "correct_option" : "D"
    }, 
    {
    "question" : " 7. Given d = {'a': 1, 'b': 2}, what is the difference between d['c'] and d.get('c', 0)",
    "options" : {
        "A" : "Both raise a KeyError",
        "B" : "d['c'] returns 0, while d.get('c', 0) raises a KeyError.",
        "C" : "d['c'] raises a KeyError, while d.get('c', 0) returns 0.",
        "D" : "d['c'] returns None, while d.get('c', 0) returns 0."
    },
    "correct_option" : "C"
    }
]

scores = 0

for dict in range(len(quiz_questions)):

    print("Welcome to the Python Quiz Game!")
    current_question =random.choice(quiz_questions)
    print(current_question["question"])
    print("Pick an option from the following")
    print(current_question["options"])
    print("Pick an option from the following")
    user_answer = input("Enter your answer (A, B, C, or D): ").strip().upper()

    if user_answer == current_question["correct_option"]:
        print("---------------------")
        print("Correct! Well done.")
        print("---------------------")
        scores += 1
    elif user_answer not in current_question["options"]:
        print("-" * 40 )
        print("Invalid Option. Please choose a valid option (A, B, C, D)")
        print("-" * 40 )
        continue
    else:
        print("-" * 40 )
        print(f"Incorrect. The correct answer is {current_question['correct_option']}")
        print("-" * 40 )

print("------------------------------------------------------------")
print(f"Your final score is : {scores} out of {len(quiz_questions)}")
print("------------------------------------------------------------")