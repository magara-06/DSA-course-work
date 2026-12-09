#searching for student in a list
def search_Student(student_list, target_name):
    for i in range(len(student_list)):
        if student_list[i] == target_name:
            return f'{target_name} is found at index {i}'
    return f'{target_name} is not found in the list'


print(search_Student(['John', 'Alice', 'Bob', 'Eve'], 'Bob'))

#removing duplicates without using sets and preserving the order of the list
def remove_duplicates(arr):
    no_duplicates = []
    
    for item in arr:
        if item not in no_duplicates:
            no_duplicates.append(item)
        else:
            continue
        
        
    return no_duplicates

numbers  = [10,20,10,30,20,40,30,50]
print(remove_duplicates(numbers))


#Write a function: insert_at_position(list, position, value)that inserts a value at a specified position. The function should reject invalid positions.
def insert_At_position(arr,position, value):
    
    #check for the invalid position
    if isinstance(position, int) and 0 <= position < len(arr):
        arr.insert(position, value)
        print(f'{value} has been inserted at position {position}')
        print(f'Updated list: {arr}')
    else:
        print("The position is not valid")
        


insert_At_position([1,2,3,4,5], 2, 10)


#deletion of an array element  froma a specified position
def remove_at_position(arr, position):
    #check for the valid conditions
    
    if isinstance(position, int) and 0 <= position < len(arr):
        item_removed = arr.pop(position)
        arr.pop(position)
        
        return item_removed
    
    else:
        return -1
    
print(remove_at_position([10,20,30,40,50], 3))

def find_second_highest(arr):
    highest = arr[0]
    
    #1.find the highest first
    for item in arr:
        if highest < item:
            highest = item
    
    #2. remove the highest and find the second highest
    arr.remove(highest)
    
    highest = arr[0]
    
    for item in arr:
        if highest < item:
            highest = item
            
    return highest

print(find_second_highest([10,20,30,40,50]))
    
    
    
def second_highest(my_arr):
    
    arr = set(my_arr)
    
    highest = max(arr)
    
    arr.remove(highest)
    
    return max(arr)

print(second_highest([67, 85, 92, 74, 92, 81, 68]))

