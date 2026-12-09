def binary_search(array, target):
    low_index = 0
    high_index = len(array) - 1

    while low_index <= high_index:
        middle_index = (low_index + high_index) // 2

        if array[middle_index] == target:
            return middle_index
        elif array[middle_index] < target:
            low_index = middle_index + 1
        else:
            high_index = middle_index - 1

    return "not found"

numbers = [10, 20,30,40,50,60,70,80,90];
target_number = 20

print(binary_search(numbers, target_number));