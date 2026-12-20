import sqlite3
import author
from auth.auth_db import login_required
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

def view_all_borrow_db():
    try:
        cursor.execute(
        f'''
        SELECT * FROM borrow_records
        '''
        )
        all_borrow = cursor.fetchall()
        if all_borrow:
                return all_borrow
        return False
    except Exception as e:
        pass

@login_required
def borrow_book_db(key,status):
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




def borrow_book_available_db(key,status):
    if status:
        try:
            cursor.execute(f"SELECT * FROM books WHERE book_id = ?", (key,))
            book = cursor.fetchone()
            if book is None:
                return None
            total_copies = book[4] 
            available_copies = book[5]
            if available_copies > 0:
                return True
            else:
                return False
        except Exception as e:
            print(f"Error searching books: {e}")
            return []
    else:
        try:
            cursor.execute(f"SELECT * FROM books WHERE isbn = ?", (key,))
            book = cursor.fetchone()            
            if book is None:
                return None
            available_copies = book[5]
            if available_copies > 0:
                return True
            else:
                return False
        except Exception as e:
            print(f"Error searching books: {e}")
            return []

    