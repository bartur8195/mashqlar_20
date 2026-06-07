questions = {
    "Python qaysi yilda yaratilgan?": "1991",
    "2 + 2 = ?": "4",
    "O'zbekiston poytaxti?": "Toshkent"
}

score = 0

for question, answer in questions.items():
    user_answer = input(question + " ")

    if user_answer.lower() == answer.lower():
        print("To'g'ri")
        score += 1
    else:
        print("Noto'g'ri")

print(f"\nNatija: {score}/{len(questions)}")
