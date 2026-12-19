from auth.auth import registration,login
from books.book_inp import add_book,view_all_books,update_book,delete_book
import author 
        
def main():
    while True:
        print("LIBRARY MANAGEMENT SYSTEM")
        choice = input("Enter your Choice\n1.Register\n2.Login\n3.Exit\n")
        if choice == '1':
            registration()
        elif choice == '2':
            login()
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

    if author.current_user:
        while True:
            choice = ""
            if author.current_user.get("role") == "admin":
                print("Admin Menu (Logged in as: admin)")
                choice = input("""Enter your choice\n
                               1.Add Book\n
                               2.View All Books\n
                               3.Update Book\n
                               4.Delete Book\n
                               5.View All Borrow Records\n
                               6.View All Memebrs\n
                               7.Browse All Books\n
                               8.Search Books\n
                               9.Logout""")
                if choice == "1":
                    add_book()
                elif choice == "2":
                    view_all_books()
                elif choice == "3":
                    update_book()
                elif choice == "4":
                    delete_book()
            elif author.current_user.get("role") == "member":
                choice = input("""Enter your Choice\n
                                1.Browse All Books\n
                                2.Search Books\n
                                3.Borrow a Book\n
                                4.Return a Book\n
                                5.My Borrow History\n
                                6.Logout\n""")
