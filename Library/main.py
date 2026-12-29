from dbinit import init_db
from auth.auth import registration, login
from auth.auth_db import logout
from books.book_inp import add_book, view_all_books, update_book, delete_book, search_book
from borrow.borrow_inp import view_all_borrow, borrow_book, return_book, my_borrow_history
from user.user_inp import view_all_members
import author


def main():
    # Ensure database and tables exist before any operations
    init_db()
    #Run the main CLI loop for authentication and role-based menus
    while True:
        print("LIBRARY MANAGEMENT SYSTEM")
        choice = input("Enter your Choice\n1. Register\n2. Login\n3. Exit\n").strip()
        if choice == '1':
            registration()
        elif choice == '2':
            login()
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

        # Enter role-based menu once a user logs in
        if author.current_user:
            while True:
                choice = ""
                if author.current_user and author.current_user[2] == "admin":
                    print("Admin Menu (Logged in as: admin)")
                    choice = input(
                        "Enter your choice\n"
                        "1. Add Book\n"
                        "2. View All Books\n"
                        "3. Update Book\n"
                        "4. Delete Book\n"
                        "5. View All Borrow Records\n"
                        "6. View All Members\n"
                        "7. Search Books\n"
                        "8. Logout\n"
                    ).strip()
                    if choice == "1":
                        add_book()
                    elif choice == "2":
                        view_all_books()
                    elif choice == "3":
                        update_book()
                    elif choice == "4":
                        delete_book()
                    elif choice == "5":
                        view_all_borrow()
                    elif choice == "6":
                        view_all_members()
                    elif choice == "7":
                        search_book()
                    elif choice == "8":
                        logout()
                        break
                    else:
                        print("Invalid Choice")
                elif author.current_user and author.current_user[2] == "member":
                    choice = input(
                        "Enter your Choice\n"
                        "1. Browse All Books\n"
                        "2. Search Books\n"
                        "3. Borrow a Book\n"
                        "4. Return a Book\n"
                        "5. My Borrow History\n"
                        "6. Logout\n"
                    ).strip()
                    if choice == "1":
                        view_all_books()
                    elif choice == "2":
                        search_book()
                    elif choice == "3":
                        borrow_book()
                    elif choice == "4":
                        return_book()
                    elif choice == "5":
                        my_borrow_history()
                    elif choice == "6":
                        logout()
                        break
                    else:
                        print("Invalid Choice")


if __name__ == "__main__":
    main()
