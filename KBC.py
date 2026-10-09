# Create a program capable of displaying questions to the user like KBC.
# Use list data type to store the questions and their correct answers

questions = [
    ["Which language was used to create Instagram?", "python", "javascript", "php", "java", 2],
    ["Which company developed Python?", "microsoft", "google", "beehive", "guido van rossum", 4],
    ["What does HTML stand for?", "hyper text markup language", "high tech modern language", "home tool markup language", "hyperlinks and text markup language", 1],
    ["Which year was Python released?", "1989", "1991", "1993", "1995", 2],
    ["What is the capital of France?", "london", "berlin", "paris", "madrid", 3],
    ["Which planet is closest to the sun?", "venus", "mercury", "earth", "mars", 2],
    ["Who wrote the theory of relativity?", "newton", "einstein", "galileo", "hawking", 2],
    ["What is the smallest prime number?", "0", "1", "2", "3", 3],
    ["Which country is the largest by area?", "canada", "china", "usa", "russia", 4],
    ["What is the chemical symbol for gold?", "go", "gd", "au", "ag", 3],
]

levels = [1000, 2000, 3000, 5000, 10000, 20000, 40000, 80000, 160000, 320000,640000]

money = 0
for i in range(0, len(questions)):
    question = questions[i]
    print(f"\nQuestion for Rs. {levels[i]}")
    print(f"{question[0]}")
    print(f"a. {question[1]}             b. {question[2]}")
    print(f"c. {question[3]}             d. {question[4]}")
    
    reply = int(input("Enter your answer (1-4): "))
    if reply == question[5]:
        print(f"Correct answer! You have won Rs. {levels[i]}")
        money = levels[i]
    else:
        print(f"Wrong answer! The correct answer was option {question[5]}")
        break

print(f"\nYour total winnings: Rs. {money}")