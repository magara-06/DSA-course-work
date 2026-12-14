def question_3():
    numbers = [10, 20, 30, 40, 50]
    print("Start:", numbers)

    numbers.append(60)
    print("Add 60 at the end:", numbers)

    numbers.insert(0, 5)
    print("Add 5 at the beginning:", numbers)

    numbers.insert(numbers.index(30), 25)
    print("Insert 25 between 20 and 30:", numbers)

    numbers.remove(40)
    print("Delete 40:", numbers)

    del numbers[0]
    print("Delete the first element:", numbers)

question_3()