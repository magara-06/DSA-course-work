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
    }
}
#function to  look up if the book exist and then return the book
def search_book_by_isbn():
    book_isbn = str(input("Please enter the book identification(ISBN) number : ")).strip().upper()
    
    if book_isbn in library:
        return book_isbn
    else:
        return False

#function to add a book to the library
def add_book_to_library():
    book = search_book_by_isbn()
    
    if book :
        print(f"The book : {library[book]} already exist in the library")
        return
    
    title = str(input("Please enter the book title : ")).capitalize().strip()
    author= str(input("Please enter the book author : ")).capitalize().strip()
    category = str(input("Please enter the book category : ")).capitalize().strip()
    available  = True
    
    library[book] = {
        "Title" : title,
        "Author" : author,
        "Category":category,
        "Available":available
    }
    
#function to search the book by title
def search_book_by_title():
    
    title=str(input("Please enter the book title you wish to search for : ")).capitalize().strip()
    
    for book in library:
        if title == library[book]["Title"]:
            print(f"The book : {book} found")
            return
        
    print("Book not found in the library")

search_book_by_title()