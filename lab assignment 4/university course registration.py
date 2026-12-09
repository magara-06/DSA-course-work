"""

  create a course registration system that does the following : 
  
    1.store students
    2.store courses
    3.Allow students to register for courses
    4.Prevent duplicate course registration
    5.display courses taken by a student
    6.display students registered for a particular course
    7.Determine the number of students taking each course
    8.Allow students to drop a course
    9.Determine courses shared by two students
    
"""

students = {
    "CS001" : {"Programming", 'Networking',"Database"},
    "CS002":{'Math', 'Eng',"Sci"},
    "CS003":{"Math", "Programming","Networking"}
}

courses = {"Programming", 'Networking',"Database","Math", 'Eng',"Sci"}

#function to store a student in the system
def store_student():
    
    student =  str(input("Enter the student reg number : ")).upper().strip()
    
    if student in students:
        print("Student already exists!!")
        return
    
    students[student] = set()
    
    print(students)
    print("student was added successfully in the system")
    
#function to store the courses we offer
def store_course():
    
    course = str(input("Enter the course you wish to add: ")).capitalize().strip()
    
    if course in courses:
        print("course already exists")
        return
    
    courses.add(course)
    print("course added successfully")
    
    
#writing a function to store a course
def register_course():
    student = str(input("Enter the student reg number : ")).upper().strip()

    if student not in students:
        print("Student not registered")
        return
 
    #number of courses we want to register
    number_of_courses = int(input("How many courses do you wish to register : "))


    if number_of_courses < 1:
        print("Please register at least one course")
        return

    #looks for the available courses that have not yet been registered by the student
    available_courses = courses - students[student]
    
    #displaying the available courses to the student
    print(f"Available courses for registration: {available_courses}")
    
    
    #condition to ascertain that students only registers the courses that we offer
    if number_of_courses > len(available_courses):
        print(f"The student can only register {len(available_courses)} more course(s)")
        return

    registered_count = 0

    while registered_count < number_of_courses:
        course = str(input(
            f"Enter course {registered_count + 1} of {number_of_courses}: "
        )).capitalize().strip()

        if course not in courses:
            print(f"{course} is not offered by the university")
            continue

        if course in students[student]:
            print(f"Course: {course} already registered")
            continue

        students[student].add(course)
        registered_count += 1
        print(f"{course} registered successfully")

    print(f"Registration complete: {registered_count} course(s) registered")
    
#function to display courses registered by a student
def display_course_for_student():
    
    student_reg_no  = str(input("Enter the student reg number : ")).upper().strip()
    
    if student_reg_no not in students:
        print("student not registered")
        return
    
    print(f"{students[student_reg_no]}")
    
    return student_reg_no
    
#function to allow a student to drop a course
def drop_course():
    student =  display_course_for_student()
    
    if student:
        
       course = str(input("Enter the course you wish to drop: ")).capitalize().strip()
       students[student].remove(course)
       print(f"{course} successfully dropped")
    
    else:
        print("Deletion not successfull")

#function to display students taking a particular course
def students_for_course():
    
    course = str(input("Enter the course you wish to find student for:  ")).capitalize().strip()
    
    studs = []
    
    for student,courses in students.items():
        if course in courses: 
            studs.append(student)
        
    
    if len(studs) == 0:
        print(f"No student was found for {course}")
    
    return studs
            
#function to determine the number of students taking each course
def students_per_course():
    
    registration = {}
    
    for courses_registered_per_student in students.values():
        for course in courses_registered_per_student:
            if course not in registration:
                registration[course] = 1
            else:
                registration[course] += 1
    
    print(registration)
    return registration
            
        
#function to determine a course shared by two students
def course_by_two():
    stds = students_per_course()
    
    courses_by_2 = []
    
    for course, number in stds.items():
        if number >= 2:
            courses_by_2.append(course)
    
    return courses
    
    
print(course_by_two())
    

while True:
    print("1. Store a student")
    print("2. Store a course")
    print("3. Register a student for a course")
    print("4. Display courses registered by a student")
    print("5. Display students registered for a particular course")
    print("6. Determine the number of students taking each course")
    print("7. Allow students to drop a course")
    print("8. Determine courses shared by two students")
    print("9.Exit")
    
    choice = int(input("Input choice you want to perfom : "))
    
    if choice == 1:
        store_student()
    elif choice == 2:
        store_course()
    elif choice == 3:
        register_course()
    elif choice == 4:
        display_course_for_student()
    elif choice == 5:
        students_for_course()
    elif choice == 6:
        students_per_course()
    elif choice == 7:
        drop_course()
    elif choice == 8:
        course_by_two()
    elif choice == 9:
        break

