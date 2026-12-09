"""
Given: student = ("John", 21, "Computer Science", 78) 
Write a program to display:  name  age  course  mark 

"""
student = ("John", 21, "Computer Science", 78) 

print("Name: ", student[0])
print("Age: ", student[1])
print("Course: ", student[2])
print("Mark: ", student[3])

"""
 Given: student = ("Mary", 22, "Computer Science")
 Write a program that assigns the three values to three variables. 
 
"""
student = ("Mary", 22, "Computer Science")
name, age, course = student
print("Name: ", name)
print("Age: ", age)
print("Course: ", course)


"""
Create a set containing: Python Java Python C++ Java PHP Display its contents. 

"""
languages = { "Python", "Java", "Python", "C++" ,"Java" ,"PHP"}
for language in languages:
    print(f"language : {language}")
    
"""
13. Given: courses = {"Programming", "Database", "Networking"} 
Write a program that adds: Algorithms Operating Systems 

"""
courses = {"Programming", "Database", "Networking"} 

#program that adds algorithms
courses.add("Algorthims")
courses.add("Operating System")

courses.remove("Programming")
print(courses)


"""
15. Give students: 
python_students = {"John", "Mary", "Peter", "Jane"} 
java_students = {"Peter", "Jane", "David", "Ann"} 
Write programs to find: 
  1. Students taking both Python and Java. 
  2. Students taking either Python or Java. 
  3. Students taking Python but not Java. 
"""

python_students = {"John", "Mary", "Peter", "Jane"} 
java_students = {"Peter", "Jane", "David", "Ann"} 

python_and_java  = python_students.intersection(java_students)
python_or_java = python_students.difference(java_students)
either = python_students.symmetric_difference(java_students)

print(python_and_java)
print(python_or_java)
print(either)