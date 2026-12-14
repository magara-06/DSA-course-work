"""
Project 6: Student Attendance System Design a system for recording student attendance.

For each lecture, record:
     Student registration number 
     Date
     Present/Absent

The system should answer:
    1. How many times has a student attended? 
    2. What percentage of classes has a student attended? 
    3. Which students have attendance below 75%? 
    4. Who attended a particular lecture? 
    5. Who missed a particular lecture?
     
Possible structure attendance = { "CS001": { "2026-10-01": True, "2026-10-03": False, "2026-10-05": True } } 

Example: 
   def attendance_percentage(reg): 
        records = attendance[reg] 
        total = len(records) 
        present = sum(records.values())
        return (present / total) * 100 
"""

#creating a student attendance system class

attendances = {
    "CS001": { "2026-10-01": True, "2026-10-03": False, "2026-10-05": True } ,
    "CS002": { "2026-10-01": False, "2026-10-03": False, "2026-10-05": True } ,
    "CS003": { "2026-10-01": True, "2026-10-03": True, "2026-10-05": False,"2026-10-07":True }
}

#function to calculate how many times a student has attended
def number_of_attendaces():

    attendance = 0

    reg_no = str(input("Please enter the registration number to find the attendanc of the student : ")).strip().upper()


    #iterate through all the date to fund where the date value is ture and then increament the value of a student

    for attend in attendances[reg_no].values():
        if attend == True:
            attendance += 1
        else:
            continue


    return attendance


#function to determine what percentage of classes has a student attended
def attendance_percentage():

    #find the student stored records
    student = str(input("Enter the registration number to calculate attendace percentage : ")).strip().upper()

    sum = len(attendances[student])

    #Finding the number of times a student has attended the class
    attended = 0

    for attend in attendances[student].values():
        if attend :
            attended += 1

    return f'Student attendace : {(attended/ sum) * 100} %'

#function to determine which students attended classes less than 75%

def below_75_class_attendace():
    new_attendances = {}

    #calculate the attendance percentage for each student and insert them into a new dict
    for student, attendance in attendances.items():
        total_student_attendances  = len(attendance)
        student_attendance = 0

        #finds attended classes for a student attendance
        for attended in attendance.values():
            if attended :
                student_attendance += 1
            else:
                continue

        #find the percentage and append on the dictionary
        new_attendances[student] = ((student_attendance / total_student_attendances) * 100)

    #from the new dictionary find the students with less than 75%
    inattendees = []
    for student, attendance in new_attendances.items():
        if attendance < 75.00:
            inattendees.append({student : attendance})

    return inattendees

#function to determine who attended a particular lecturer and who didn't
def attended_this_lecture():

    lecture_date  = str(input("Enter the date of the lecturer yyyy-mm-dd : ")).strip().upper()

    
    lecture_class=[]

    for student, attendance in attendances.items():

       

        for lecture, did_attend in attendance.items():
            
            
            if lecture == lecture_date and did_attend == True:
                lecture_class.append(student)

    if len(lecture_class) == 0:
        return 'No student attended this lecture'
    else:
        return lecture_class

#function to determine who missed a particular lecturer 
def missed_lecture():
    #get the students who attended and then subtract from the total student list

    students_attended = attended_this_lecture()

    absentees = []

    for student in attendances:
        if student not in students_attended:
            absentees.append(student)

    return absentees


