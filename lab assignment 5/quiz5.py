# ---------- Question 5: removing duplicates without a set ----------
def question_5():
    numbers = [10, 20, 10, 30, 20, 40, 30, 50]
    unique = []

    for number in numbers:
        if number not in unique:
            unique.append(number)

    print("Original:", numbers)
    print("Without duplicates:", unique)

question_5()