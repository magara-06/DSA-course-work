def second_highest(marks):
    highest = None
    second = None

    for mark in marks:
        if highest is None or mark > highest:
            second = highest
            highest = mark
        elif mark != highest and (second is None or mark > second):
            second = mark

    return second


def question_8():
    marks = [67, 85, 92, 74, 92, 81, 68]
    result = second_highest(marks)

    print("Marks:", marks)
    if result is None:
        print("There is no second-highest distinct mark.")
    else:
        print("Second-highest distinct mark:", result)

question_8()
