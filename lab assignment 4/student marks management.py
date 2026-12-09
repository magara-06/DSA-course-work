""" created a system to manage student marks and records """

students = {
    "CS001" : {
        "name":"John Doe",
        "marks":{
            "programming":90,
            "database":68,
            "algorithm":75,
            "average":60
        }
    },
     "CS002" : {
            "name":"John Leary",
            "marks":{
                "programming":90,
                "database":68,
                "algorithm":75,
                "average":50
            }
        }
}

#function to look up for student
def look_up_for_student():
    reg_no = str(input("Enter registration number : ")).upper().strip()
    
    if not reg_no:
        return 
    
    if reg_no in students:
        return 
    else:
        return  reg_no

#function to add a new student
def add_student():
    student = look_up_for_student()
    
    if student :
        name =str(input("Enter your name : ")).capitalize().strip()
        
        students[student] = {
            "name" : name,
            "marks" : {}
        }
        
        print("Student was added successfully : ")
        print(students)
    
    else:
        print("student already exist in the database ")
    
#search student
def search_student():
    
    reg_no = str(input("Enter registration  for the student : ")).upper().strip()
    
    if not reg_no:
        print("no registation number given")
        return
    
   
    
    if reg_no in students:
        print(f"{students[reg_no]} was found")
        return reg_no
    else :
        return 
    
#recording a student marks
def record_marks():
    student = search_student()
    
    if student:
        for course in ["programming", "database", "algorithms"]:
            
            mark = float(input(f"Enter {course} marks: "))
            if 0>mark>100:
                return "Mark is beyond scope"
            students[student]["marks"][course] = mark
            print(students[student])
        
        sum = 0
        
        for mark in students[student]["marks"].values():
            sum += mark
            
        students[student]["average : "] = sum // len(students[student]["marks"])
        print("Student was added successfully")
        print(students[student])
        
        return
    
    print("student was not found in the database")

#function to display all students
def display_students():
    for student, details in students.items():
        print(f"{student} : {details}")
        
#function to get the average marks for a student
def get_average_mark():
    student = search_student()
    
    if student:
        return f" average marks : c{students[student]["marks"]["average"]}" 
    
    print("Student not found")
    
#function to get the student with the highest average
def highest_student():
    high_r=max(students,key = lambda reg_no: students[reg_no]["marks"].get('average'))
    high_avg=students[high_r]["marks"]["average"]
    high_n=students[high_r]["name"]
    print(f"Registration Number: {high_r} | Name: {high_n} | Highest: {high_avg}")
    
#function to determine whether a student has passed or failed
def pass_or_fail():
    passmark  = 50
    
    student =  search_student()
    
    if student:
        if students[student]["marks"]["average"] >= passmark:
            print(f"{students[student]} has passed")
        else:
            print(f"{students[student]} has failed")
            
            
 
#function to get all the students above a certain passmark
def students_above_passmark():
    mark=float(input("Enter mark to compare against: "))
    for reg_no,details in students.items():
        avg=details['marks']['average']
        if avg is not None and avg>=mark:
            print(f"{reg_no}:{details}")

      
while True:
    print("1. Add student ")
    print("2. Record student marks ")
    print("3. Display all the students")
    print("4. Search for a specific student")
    print("5. calculate average mark for a specific student")
    print("6. determine whether a student has passed or failed")
    print("7. display students with the highest average ")
    print("8. display students who have scored above a specific mark ")
    print("9.Exit")
    
    
    choice = int(input("Input choice you want to perfom : "))
    
    if choice == 1:
        add_student()
    elif choice == 3:
        display_students()
    elif choice == 2:
        record_marks()
    elif choice == 4:   
        search_student()
    elif choice == 5:
        get_average_mark()
    elif choice == 6:
        pass_or_fail()
    elif choice == 7:           
        highest_student()
    elif choice == 8:
        students_above_passmark()
    elif choice == 9:
        break
    else:
        print("Invalid choice!!! try again.")