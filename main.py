
from book import (add_book , 
                  view_books ,
                  search_book ,
                  update_book,
                  delete_book,
                  borrow_book,
                  return_book)

def show_menu():
     print("*" * 30)
     print("   library management system")
     print("*" * 30)
     
     print("1. Add book ")
     print("2. View books ")
     print("3. search book ")
     print("4. update book ")
     print("5. delete book ")
     print("6. borrow book")
     print("7. return book")
     print("8. exit ")
     
     
     
     
     
     
     
def main():
    while True:
        show_menu()
        
        choice = input("\n enter your choice: ")
        
        if choice == "1":
            add_book()
            # print("\n add book selected")
            
        elif choice == "2":
            view_books()
            # print("\nview book selected") 
            
        elif choice == "3":
            search_book()
            # print("\n updeat student selected")
        
        elif choice == "4":
           update_book()
            
        elif choice == "5":
           delete_book()
            
        elif choice == "6":
           borrow_book()
        
        elif choice == "7":
            return_book()  
            
        elif choice == "8":
            print("Thank you for using library managment system")
            break
            
        else:
            print("invaild choice ! please try again ")
            
            
 
 
        
    
    
     
     
     
     
     
     
     
if __name__ == "__main__":
    main()
