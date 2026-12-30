from borrow.borrow_db import (
    view_all_borrow_db,
    borrow_book_db,
    borrow_book_available_db,
    my_borrow_history_db,
    return_book_db,
)
from auth.auth_db import admin_required, login_required


@admin_required
def view_all_borrow():
    """Display all borrow records."""
    borrow_records = view_all_borrow_db()
    if borrow_records:
        print("\nALL BORROW RECORDS")
        print(borrow_records)
        print("-" * 80)
        for r in borrow_records:
            ret_date = r[5] if r[5] else "Not returned"
            print(f"Record ID: {r[0]} | User : {r[1]} | Book : {r[2]} | Borrowed: {r[3]} | Due: {r[4]} | Returned: {ret_date} | Status: {r[6]}")
        print("-" * 80)
    else:
        print("NO BORROW RECORDS")


@login_required
def borrow_book():
    """Prompt the user to borrow a book by ID or ISBN."""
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


@login_required
def my_borrow_history():
    """Display borrow history for the currently logged-in member."""
    history = my_borrow_history_db()
    if history:
        print("\nMY BORROW HISTORY")
        print("-" * 80)
        for r in history:
            ret_date = r[4] if r[4] else "Not returned"
            print(f"Record ID: {r[0]} | Title: {r[1]} | Borrowed: {r[2]} | Due: {r[3]} | Returned: {ret_date} | Status: {r[5]}")
        print("-" * 80)
    else:
        print("NO BORROW HISTORY")


@login_required
def return_book():
    """Prompt the member for a borrow record ID and return the book."""
    while True:
        history = my_borrow_history_db()
        if not history:
            print("You have no borrowed books to return.")
            break

        print("\nMY BORROW HISTORY")
        print("-" * 80)
        for r in history:
            if r[4]:
                continue
            ret_date = r[4] if r[4] else "Not returned"
            print(f"Record ID: {r[0]} | Title: {r[1]} | Borrowed: {r[2]} | Due: {r[3]} | Returned: {ret_date} | Status: {r[5]}")
        print("-" * 80)

        choice = input("Enter the Record ID to return (or 'q' to exit): ").strip()
        if choice.lower() == "q":
            print("Return cancelled.")
            break
        if not choice.isdigit():
            print("Please enter a valid numeric Record ID.")
            continue

        if return_book_db(int(choice)):
            break
