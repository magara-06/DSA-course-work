
students = []


# 1. Register a student
def register_student():
    reg_no = input("Enter registration number: ")

    # Check for duplicate registration numbers
    for student in students:
        if student["reg_no"] == reg_no:
            print("Error: Registration number already exists!")
            return

    name = input("Enter student name: ")
    course = input("Enter course: ")

    student = {
        "reg_no": reg_no,
        "name": name,
        "course": course
    }

    students.append(student)

    print("Student registered successfully!")


# 2. Display all students
def display_students():
    if len(students) == 0:
        print("No students registered.")
        return

    print("\n--- REGISTERED STUDENTS ---")

    for student in students:
        print("Registration Number:", student["reg_no"])
        print("Name:", student["name"])
        print("Course:", student["course"])
        print("-------------------------")


# 3. Search for a student
def search_student():
    reg_no = input("Enter registration number to search: ")

    for student in students:
        if student["reg_no"] == reg_no:
            print("\nStudent Found!")
            print("Registration Number:", student["reg_no"])
            print("Name:", student["name"])
            print("Course:", student["course"])
            return

    print("Student not found.")


# 4. Delete a student
def delete_student():
    reg_no = input("Enter registration number to delete: ")

    for student in students:
        if student["reg_no"] == reg_no:
            students.remove(student)
            print("Student deleted successfully!")
            return

    print("Student not found.")


# 5. Count students
def count_students():
    print("Total registered students:", len(students))


# Main menu
while True:
    print("\n===== STUDENT REGISTRATION SYSTEM =====")
    print("1. Register Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Count Students")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        register_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        count_students()

    elif choice == "6":
        print("Exiting system. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
