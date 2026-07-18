from database import load_books, save_books

books = load_books()

def find_book_by_id(book_id):
    for book in books:
        if book['id'] == book_id:
            return book
        
    return None
    

def add_book():
    book_id = input("enter book id: ")
    title = input("enter book title: ")
    author = input("enter author name: ")
    category = input("enter category: ")
    available = True
    borrower =input("enter borrower name: ")
    
    book = {
        "id" : book_id,
        "title" : title,
        "author" : author,
        "category" : category,
        "available": True,
        "borrower" : borrower
    }
    
    books.append(book)
    save_books(books)
    print("\nbook added succesfully!")
    
    

def view_books():
    if not books:
        print("\n No book found")
        return
    
    print("\n======== books list ===========")
    
    for book in books:
        print("-" * 50)
        
        print(f"Id          :{book['id']}")
        print(f"Title       :{book['title']}")
        print(f"Author      :{book['author']}")
        print(f"Category    :{book['category']}")
        print(f"Borrower    :{book['borrower']}")
        status = "available" if book['available'] else "borrowed"
        print(status)
        
        print("-" * 50)
        
        
        
def search_book():
    book_id = input("enter your book id to search: ")
    
    for book in books:
        if book['id'] == book_id:
            print("\nbook found ")
    
            if book:
             print("-" * 50)
        
            print(f"Id          :{book['id']}")
            print(f"Title       :{book['title']}")
            print(f"Author      :{book['author']}")
            print(f"Category    :{book['category']}")
            print(f"Borrower    :{book['borrower']}")
            status = "available" if book['available'] else "borrowed"
            print(f"status       :{status}")
        
            print("-" * 50)
        
            return
    
    else:
        print("\n Not found")
        
        
        
            
def update_book():
    book_id = input("enter book_id to update: ")
    
    book = find_book_by_id('book_id')
    
    if not book:
        print("\nbook not found ")
        return
    
    print("\nBook found")
    book['title'] = input("new title: ")
    book['author'] = input("new author: ")
    book['category'] = input("new category: ")
    book['borrower'] = input("new borrower: ")
    
    save_books(books)            
    print("\nbook update succesfully")
    
    
    
def delete_book():

    book_id = input("Enter Book ID to delete: ")

    book = find_book_by_id(book_id)

    if not book:
        print("\nBook not found.")
        return

    books.remove(book)

    
    save_books(books)

    print("\nBook Deleted Successfully!")
    
    
    
    
def borrow_book():

    book_id = input("Enter Book ID: ")

    book = find_book_by_id(book_id)

    if not book:
        print("\nBook not found.")
        return

    if not book["available"]:
        print("\nThis book is already borrowed.")
        return

    borrower = input("Enter Borrower Name: ")

    book["available"] = False
    book["borrower"] = borrower

    save_books(books)

    print("\nBook Borrowed Successfully!")
    
    
    
def return_book():

    book_id = input("Enter Book ID: ")

    book = find_book_by_id(book_id)

    if not book:
        print("\nBook not found.")
        return

    if book["available"]:
        print("\nThis book is already available in the library.")
        return

    book["available"] = True
    book["borrower"] = ""

    save_books(books)

    print("\nBook Returned Successfully!")
    
    

    
    