# ---------- Question 6: insert at a specific position ----------
def insert_at_position(lst, position, value):
    if position < 0 or position > len(lst):
        return False
    lst.insert(position, value)
    return True

def question_6():
    numbers = [10, 20, 30]
    print("List:", numbers)

    try:
        position = int(input("Enter the position to insert at: ").strip())
        value = int(input("Enter the value to insert: ").strip())
    except ValueError:
        print("Position and value must be whole numbers.")
        return

    if insert_at_position(numbers, position, value):
        print("Inserted:", numbers)
    else:
        print(f"Invalid position. Use 0 to {len(numbers)}.")

question_6()