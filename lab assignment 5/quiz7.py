# ---------- Question 7: delete an element at a position ----------
def delete_at_position(lst, position):
    if position < 0 or position >= len(lst):
        raise IndexError("Position out of range")
    return lst.pop(position)


def question_7():
    numbers = [10, 20, 30, 40]
    print("List:", numbers)

    try:
        position = int(input("Enter the position to delete: ").strip())
        deleted = delete_at_position(numbers, position)
    except ValueError:
        print("Position must be a whole number.")
        return
    except IndexError:
        print(f"Invalid position. Use 0 to {len(numbers) - 1}.")
        return

    print(f"Deleted {deleted}. List is now: {numbers}")

question_7()