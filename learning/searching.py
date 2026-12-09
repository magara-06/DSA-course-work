
tasks = []

# 1. Add a task
def add_task():
    description = input("Enter task description: ")

    task = {
        "description": description,
        "completed": False
    }

    tasks.append(task)
    print("Task added successfully!")


# 2. Display all tasks
def display_tasks():
    if len(tasks) == 0:
        print("No tasks available.")
        return

    print("\nALL TASKS")

    for i in range(len(tasks)):
        status = "Completed" if tasks[i]["completed"] else "Pending"

        print(i + 1, ".", tasks[i]["description"], "-", status)


# 3. Mark a task as completed
def complete_task():
    display_tasks()

    if len(tasks) == 0:
        return

    number = int(input("Enter task number to complete: "))

    if number >= 1 and number <= len(tasks):
        tasks[number - 1]["completed"] = True
        print("Task marked as completed!")
    else:
        print("Invalid task number.")


# 4. Delete a task
def delete_task():
    display_tasks()

    if len(tasks) == 0:
        return

    number = int(input("Enter task number to delete: "))

    if number >= 1 and number <= len(tasks):
        del tasks[number - 1]
        print("Task deleted successfully!")
    else:
        print("Invalid task number.")


# 5. Display only pending tasks
def display_pending():
    print("\nPENDING TASKS")

    found = False

    for i in range(len(tasks)):
        if tasks[i]["completed"] == False:
            print(i + 1, ".", tasks[i]["description"])
            found = True

    if not found:
        print("No pending tasks.")


# Main menu
while True:
    print("\n===== TO-DO LIST APPLICATION =====")
    print("1. Add Task")
    print("2. Display All Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Display Pending Tasks")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        display_tasks()

    elif choice == "3":
        complete_task()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        display_pending()

    elif choice == "6":
        print("Exiting To-Do List Application.")
        break

    else:
        print("Invalid choice. Try again.")
