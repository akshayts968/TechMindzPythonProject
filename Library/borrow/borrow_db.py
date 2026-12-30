import sqlite3
import author
from auth.auth_db import admin_required, login_required

conn = sqlite3.connect("library.db")
cursor = conn.cursor()
cursor.execute("PRAGMA foreign_keys = ON")

@admin_required
def view_all_borrow_db():
    """Return all rows from borrow_records, or False if empty."""
    try:
        cursor.execute(
            '''
            SELECT br.record_id,u.username,b.title,br.borrow_date,br.due_date,br.return_date,br.status FROM borrow_records as br JOIN users as u ON br.user_id = u.user_id  JOIN books as b ON b.book_id = br.book_id
            '''
        )
        all_borrow = cursor.fetchall()
        if all_borrow:
            return all_borrow
        return False
    except Exception:
        return False


@login_required
def borrow_book_db(key, status):
    """Borrow a book and decrement its available_copies by 1."""
    user_id = author.current_user[0]
    col = "book_id" if status else "isbn"

    try:
        cursor.execute(
            f"SELECT book_id, available_copies FROM books WHERE {col} = ?",
            (key,)
        )
        book = cursor.fetchone()

        if not book:
            print("Book not found.")
            return False

        book_id, available_copies = book
        if available_copies <= 0:
            print("No copies currently available.")
            return False

        # Record the borrow and decrement available copies in one transaction
        cursor.execute(
            '''
            INSERT INTO borrow_records (user_id, book_id)
            VALUES (?, ?)
            ''',
            (user_id, book_id)
        )

        cursor.execute(
            '''
            UPDATE books
            SET available_copies = available_copies - 1
            WHERE book_id = ?
            ''',
            (book_id,)
        )

        conn.commit()
        print("Book borrowed successfully.")
        return True

    except Exception as e:
        conn.rollback()
        print(f"An error occurred while borrowing the book: {e}")
        return False

@login_required
def borrow_book_available_db(key, status):
    """Check whether a book exists and has available copies."""
    col = "book_id" if status else "isbn"
    try:
        cursor.execute(f"SELECT * FROM books WHERE {col} = ?", (key,))
        book = cursor.fetchone()
        if book is None:
            return None
        available_copies = book[5]
        return available_copies > 0
    except Exception as e:
        print(f"Error searching books: {e}")
        return []


@login_required
def my_borrow_history_db():
    """Return borrow records for the currently logged-in member."""
    user_id = author.current_user[0]
    try:
        cursor.execute(
            '''
            SELECT br.record_id, b.title, br.borrow_date, br.due_date, br.return_date, br.status
            FROM borrow_records br
            JOIN books b ON br.book_id = b.book_id
            WHERE br.user_id = ?
            ''',
            (user_id,)
        )
        data = cursor.fetchall()
        if data:
            return data
        return False
    except Exception as e:
        print(f"Error fetching borrow history: {e}")
        return False


@login_required
def return_book_db(record_id):
    """Mark a borrowed record as returned and increment available_copies by 1."""
    user_id = author.current_user[0]
    try:
        cursor.execute(
            '''
            SELECT book_id, status FROM borrow_records
            WHERE record_id = ? AND user_id = ?
            ''',
            (record_id, user_id)
        )
        record = cursor.fetchone()

        if not record:
            print("No borrow record found with this Record ID.")
            return False

        book_id, status = record
        if status == "returned":
            print("This book has already been returned.")
            return False

        # Update borrow record and restore available copies in one transaction
        cursor.execute(
            '''
            UPDATE borrow_records
            SET status = 'returned', return_date = CURRENT_DATE
            WHERE record_id = ? AND user_id = ?
            ''',
            (record_id, user_id)
        )

        cursor.execute(
            '''
            UPDATE books
            SET available_copies = available_copies + 1
            WHERE book_id = ?
            ''',
            (book_id,)
        )

        conn.commit()
        print("Book returned successfully.")
        return True

    except Exception as e:
        conn.rollback()
        print(f"An error occurred while returning the book: {e}")
        return False
