from books.book_db import (
    add_book_db,
    view_all_books_db,
    update_book_db,
    is_book_exists_db,
    delete_book_db,
    search_book_db,
)
from auth.auth_db import admin_required,login_required

def is_greater_than_zero(data):
    #Return True if data is a positive integer string.
    if data.isdigit() and int(data) > 0:
        return True
    print("Enter an Integer Greater than 0")
    return False


def final_check():
    #Ask the user for yes/no confirmation before saving changes.#
    while True:
        choice = input("Are you sure\n1. Yes\n2. No\n").strip()
        if choice == "1":
            return True
        elif choice == "2":
            return False
        else:
            print("Entered Wrong Choice")

@admin_required
def add_book():
    #Collect book details from the user and save a new book.
    while True:
        book_name = ""
        author = ""
        isbn = ""
        total_copies = ""
        available_copies = ""
        while not book_name:
            book_name = input("Enter Book name: ").strip()
        while not author:
            author = input("Enter Author name: ").strip()
        while not isbn:
            isbn = input("Enter ISBN code: ").strip()
        while not total_copies:
            total_copies = input("Enter the no. of copies: ").strip()
            status = is_greater_than_zero(total_copies)
            if status:
                total_copies = int(total_copies)
            else:
                total_copies = ""
        available_copies = None
        while available_copies is None:
            raw_avail = input("Enter the no. of available copies: ").strip()
            if not raw_avail.isdigit():
                print("Enter a non-negative integer.")
                continue
            val = int(raw_avail)
            if val > total_copies:
                print(f"Available copies cannot exceed total copies ({total_copies}).")
                continue
            available_copies = val
        book = {
            "book_name": book_name,
            "author": author,
            "isbn": isbn,
            "total_copies": total_copies,
            "available_copies": available_copies,
        }
        status = add_book_db(book)
        if status:
            break
        elif status is None:
            print("Data has no value for Book")

@login_required
def view_all_books():
    #Display all books in the library.#
    books = view_all_books_db()
    if books:
        print("\nALL BOOKS")
        print("-" * 70)
        for book in books:
            print(f"ID: {book[0]} | Title: {book[1]} | Author: {book[2]} | ISBN: {book[3]} | Copies: {book[5]}/{book[4]}")
        print("-" * 70)
    else:
        print("No Books in the Library")

@admin_required
def update_book():
    #Prompt for a book ID or ISBN and update selected fields.
    while True:
        key = ""
        while not key:
            key = input("Enter the Book id or ISBN (or 'q' to cancel): ").strip()
        if key.lower() == "q":
            return

        status = key.isdigit() and int(key) > 0
        if not is_book_exists_db(key):
            print("Given Book id or ISBN is incorrect")
            continue

        title = ""
        author = ""
        isbn = ""
        total_copies = ""

        while True:
            choice = input(
                "Enter your Choice\n"
                "1. Update Title\n"
                "2. Change Author\n"
                "3. Change ISBN\n"
                "4. Update No. of Copies\n"
                "5. Update No. of Available Copies\n"
                "6. Save\n"
                "7. Clear\n"
                "8. Exit\n"
            ).strip()
            if choice == "1":
                title = ""
                while not title:
                    title = input("Enter new value for Title: ").strip()
            elif choice == "2":
                author = ""
                while not author:
                    author = input("Enter new value for Author: ").strip()
            elif choice == "3":
                isbn = ""
                while not isbn:
                    isbn = input("Enter new value for ISBN: ").strip()
            elif choice == "4":
                while True:
                    raw_copies = input("Update Total Copies: ").strip()
                    if is_greater_than_zero(raw_copies):
                        total_copies = int(raw_copies)
                        break
            elif choice == "5":
                print("Not able to update available copies")
            elif choice == "6":
                book = {
                    "title": title,
                    "author": author,
                    "isbn": isbn,
                    "total_copies": total_copies,
                }
                if not any(v != "" for v in book.values()):
                    print("No changes to save.")
                    continue
                if final_check():
                    update_book_db(book, key, status)
                    return
            elif choice == "7":
                title = ""
                author = ""
                isbn = ""
                total_copies = ""
                print("Cleared pending changes.")
            elif choice == "8":
                return
            else:
                print("Invalid choice.")

@admin_required
def delete_book():
    #Prompt for a book ID or ISBN and delete the matching book.
    while True:
        key = ""
        while not key:
            key = input("Enter the Book id or ISBN: ").strip()
        status = is_greater_than_zero(key)
        is_book_exist = is_book_exists_db(key)
        if is_book_exist:
            md_status = delete_book_db(key, status)
            if md_status:
                break
            elif md_status is None:
                pass
            else:
                continue
        else:
            print(f"You entered a Wrong {'Id' if status else 'ISBN'}")

@login_required
def search_book():
    #Search books by title, author, or ISBN.
    while True:
        choice = input("Search Book by:\n1. Title\n2. Author\n3. ISBN\n4. Exit\nEnter your choice: ").strip()
        title = ""
        author = ""
        isbn = ""
        books = []
        if choice == '1':
            while not title:
                title = input("Enter book title: ").strip()
            books = search_book_db(title=title)
        elif choice == '2':
            while not author:
                author = input("Enter author name: ").strip()
            books = search_book_db(author=author)
        elif choice == '3':
            while not isbn:
                isbn = input("Enter ISBN: ").strip()
            books = search_book_db(isbn=isbn)
        elif choice == '4':
            print("Search Cancelled")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")
            continue

        if not books:
            print("No books found matching your search.")
            continue

        print(f"\nFound {len(books)} book(s):")
        print("-" * 70)
        for book in books:
            print(f"ID: {book[0]} | Title: {book[1]} | Author: {book[2]} | ISBN: {book[3]} | Copies: {book[5]}/{book[4]}")
        print("-" * 70)
