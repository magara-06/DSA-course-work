"""
Write a Python program that creates a list containing the 
names of five students and displays each student's name on a 
separate line. Expected output: John Mary Peter Jane David 

"""

def display_student_names():
    # Create a list of student names
    students = ["John", "Mary", "Peter", "Jane", "David"]
    
    # Display each student's name on a separate line
    for student in students:
        print(student)
        
display_student_names()

"""
  2. Create the following list: marks = [65, 72, 48, 80, 55] 
  Write a program that: 
  1. Prints the first mark.
  2. Prints the last mark. 
  3. Prints the third mark.
  4. Prints all marks. 

"""

marks = [65,72,48,80,55]
#printing the first mark
print("first mark: ", marks[0])

#printing the last mark
lastIndex = len(marks) - 1
print("Last mark : ", marks[lastIndex])

#printing the third mark
print("Third mark: ",marks[2])

#printing all marks
for mark in marks:
    print(mark)


"""
  Given: numbers = [10, 20, 30, 40] 
  Write a program to: 
  1. Add 50 at the end.
  2. Insert 15 between 10 and 20. 
  3. Display the resulting list. 
  
"""

numbers = [10, 20, 30, 40] 

# 1. add 50 at the end
numbers.append(50)

#2 . insert 15 between 10 and 20
numbers.insert(1, 15)

#3 display the resulting list
for number in numbers:
    print(number)
    
"""
  Given: numbers = [10, 20, 30, 40, 50] 
 Write a program that: 
 1. Deletes 30. 
 2. Deletes the last element.
 3. Displays the resulting list. 
 
"""
# deletes 30
numbers.remove(30)

# deletes the last element
numbers.pop()

#display teh resulting list
print("Resulting list : ")
for number  in numbers:
    print(number, end=" ")
    

"""
 5. Write a program that asks the user to enter a student's name 
 and searches for the name in a list.
  
"""

students = ["John", "Mary", "Peter", "Jane", "David"]
name = input("What is your name: ")

def search_name(name, students):
    if name in students:
        print("name is in the database")
    else:
        print("Name not found")
            
 

search_name(name, students)

"""
  6. Write a program that 
  stores the marks of 10 students in a list and calculates: 
   total 
   average 
   highest mark 
   lowest mark 
  
"""

def arithmetic_list(mylist):
    sum = 0
    
    if len(mylist) != 10:
        return 
    
    
    for mark in mylist:
        sum += mark
    
    print("Total : ", sum)
    
    average = sum / 10
    
    print("Average : ", average)
    
    mylist.sort(reverse = True)
    
    print("Highest mark : ", mylist[0])
    
    print("Lowest mark : ", mylist[9])
    
new_marks = [10,20,30,40,50,60,70,80,90,100]

arithmetic_list(new_marks)


"""
  7. Given: numbers = [10, 20, 10, 30, 20, 40, 10, 50] 
  Write a program that creates another list containing each number only once. 
  
"""
def remove_duplicate(arr):
    new_arr = set(arr)
    
    return list(new_arr)

numbers_1 = [10, 20, 10, 30, 20, 40, 10, 50] 

print(remove_duplicate(numbers_1))

"""
Create a tuple containing five programming languages and display each language. 

"""

languages = ("python", "javascript","swift","Ruby", "java")

for language in languages:
    print(language)
