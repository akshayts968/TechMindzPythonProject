from borrow.borrow_db import view_all_borrow_db, borrow_book_db, borrow_book_available_db


def view_all_borrow():
    #Display all borrow records.
    borrow_records = view_all_borrow_db()
    if borrow_records:
        print("The Borrow Records")
        print(borrow_records)
    else:
        print("NO BORROW RECORDS")


def borrow_book():
    #Prompt the user to borrow a book by ID or ISBN.
    while True:
        choice = input("Enter your choice\n1. Borrow by ID\n2. Borrow by ISBN\n3. Exit\n").strip()
        if choice == "1":
            is_by_id = True
            label = "ID"
        elif choice == "2":
            is_by_id = False
            label = "ISBN"
        elif choice == "3":
            print("Borrow cancelled.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")
            continue

        value = ""
        while not value:
            value = input(f"Enter the Book {label}: ").strip()

        book_available = borrow_book_available_db(value, is_by_id)

        if book_available:
            borrow_book_db(value, is_by_id)
            break
        elif book_available is None:
            print(f"No book in database with this {label}.")
        else:
            print("Book not available as all copies are already borrowed.")
