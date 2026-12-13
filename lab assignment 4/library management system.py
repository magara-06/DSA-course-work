#generating a library management system

"""
Develop a simple library system that stores:
  -Book ISBN
  -Book title
  -Author
  -category
  -Availability
  
  The system should allow:
   
   1. Add a book
   2. Search for a book using ISBN
   3. Search by Title
   4. Borrow a book
   5. Return a book
   6. Display available books
   7. Display borrowed books
   8. Prevent borrowing an already borrowed book
   9. Remove a book from the system

"""

library = {
    "978001": {
        "Title":"Data Structures",
        "Author":"John Smith",
        "Category":"Computer Science",
        "Available":True
    },
    "978000":{
        "Title":"Data",
        "Author":"John Smith",
        "Category":"Computer Science",
        "Available":False
        
    }
}
#function to  look up if the book exist and then return the book
def search_book_by_isbn():
    book_isbn = str(input("Please enter the book identification(ISBN) number : ")).strip().upper()
    
    if book_isbn in library:
        print(f"Book {library[book_isbn]}")
        return book_isbn
    else:
        print("The book not found")
        return False

#function to add a book to the library
def add_book_to_library():
    book = search_book_by_isbn()
    
    if book :
        print(f"The book already exist in the library")
        return
    
    book_isbn = str(input("Please re-enter the book identification(ISBN) number you wish to register : ")).strip().upper()

    title = str(input("Please enter the book title : ")).capitalize().strip()
    author= str(input("Please enter the book author : ")).capitalize().strip()
    category = str(input("Please enter the book category : ")).capitalize().strip()
    available  = True
    
    library[book_isbn] = {
        "Title" : title,
        "Author" : author,
        "Category":category,
        "Available":available
    }
    
    print(f"Book {library[book_isbn]} added successfully to the library")
    
#function to search the book by title
def search_book_by_title():
    
    title=str(input("Please enter the book title you wish to search for : ")).capitalize().strip()
    
    #to return a book because the title is not unique, we will return a list of books that match the title
    book = []
    
    #to iterate through the book and its properties
    for isbn, details in library.items():
        if details['Title'] == title:
            book.append({isbn:details})
    
    #if the books are found we return this: 
    if book:
        print(f"Books found with title '{title}':")
        for b in book:
            print(f" - {b}")
    else:
        print("Book not found in the library")

#function to allow a student to borrow a book
def borrow_book():
    
    book = search_book_by_isbn()
    
    if not book:
        print("Book not found in the library")
        return
    
    if book:
        
        #if the book is available, we allow the student to borrow it and change the availability to False
        if library[book]["Available"]:
            library[book]["Available"] = False
            print(f"You have successfully borrowed the book: {library[book]}")
        else:
            print("Sorry, this book is currently not available for borrowing.")
            
#funcction to allow a student to return a book successfully

def return_book():
    book = search_book_by_isbn()
    
    if not book:
        print("Book not found in the library")
        return
    
    if book:
        
        #if the book is not available, we allow the student to return it and change the availability to True
        if not library[book]["Available"]:
            library[book]["Available"] = True
            print(f"You have successfully returned the book: {library[book]}")
        else:
            print("This book was not borrowed, so it cannot be returned.")
            
#function to display available books
def display_available_books():
    
    available  = []
    
    for isbn, book in library.items():
        if book["Available"]:
            available.append({isbn: book})
            
    print(f"The available books are : \n {available}")
    return available
            
#function to display borrowed books
def display_borrowed_books():
    
    borrowed  = []
    
    for isbn, book in library.items():
        if not book["Available"]:
            borrowed.append({isbn: book})
            
    print(f"The borrowed books are : \n {borrowed}")
    return borrowed

#function to remove a book from the library
def remove_book_from_library():
    book = search_book_by_isbn()
    
    if book:
        confirmation = str(input(f"Do you want to remove {book} from system (yes or no): ")).strip().upper()
        
        if confirmation == "YES" : 
            library.pop(book)
            print(f"{book} was removed successfully from the sytem")
            print(library)
        else:
            print("Its okay if we dont want to remove this book")
            return
    else:
        print("Book was not successfully obtanined in the system")
          
while True:
    print("========================================")
    print("Welcome to the library management system")
    print("1. Add a book")
    print("2. Search for a book using ISBN")
    print("3. Search by Title")
    print("4. Borrow a book")
    print("5. Return a book")
    print("6. Display available books")
    print("7. Display borrowed books")
    print("8. Remove a book from the system")
    
    choice = int(input("Please enter your choice : "))
    
    if choice == 1:
        add_book_to_library()
        
    elif choice == 2:
        search_book_by_isbn()
        
    elif choice == 3:
        search_book_by_title()
        
    elif choice == 4:
        borrow_book()
    
    elif choice == 5:
        return_book()
    
    elif choice == 6:
        display_available_books()
    
    elif choice == 7:
        display_borrowed_books()
    
    elif choice == 8:
        remove_book_from_library()
    else:
        print("Invalid choice. Please try again.")