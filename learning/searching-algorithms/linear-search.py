def linear_search(array, target):
    for i in range(len(array)):
        if array[i] == target:
            return i
    
    return -1

numbers = [10,20,30,40,50]
target = 30

print(linear_search(numbers, target))
    
    