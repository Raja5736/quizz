score = 0

questions = [
    ("What is the capital of France? ", "paris"),
    ("2 + 2 = ", "4"),
    ("What color is the sky? ", "blue"),
    ("Which planet is known as the Red Planet? ", "mars"),
    ("What is the capital of Pakistan? ", "islamabad"),
    ("5 x 6 = ", "30"),
    ("What is the largest ocean? ", "pacific"),
    ("What language is this program written in? ", "python"),
    ("How many days are in a week? ", "7"),
    ("What gas do humans breathe in? ", "oxygen")
]

print("=== Welcome to the Quiz ===\n")

for question, correct_answer in questions:
    answer = input(question).lower()
    if answer == correct_answer:
        print("Correct!\n")
        score += 1
    else:
        print("Wrong! Correct answer is:", correct_answer, "\n")

print("Quiz Finished!")
print("Your Score:", score, "/", len(questions))

