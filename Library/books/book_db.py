import sqlite3
from auth.auth_db import admin_required

conn = sqlite3.connect("library.db")
cursor = conn.cursor()
cursor.execute("PRAGMA foreign_keys = ON")


def is_book_exists_db(key, *args, **kwargs):
    #Check if a book exists by book_id or ISBN.
    try:
        cursor.execute(
            '''
            SELECT * FROM books WHERE book_id = ? OR isbn = ?
            ''',
            (key, key)
        )
        book = cursor.fetchone()
        if book:
            return True
        return False
    except Exception as e:
        print(f"An error occurred: {e}")
        return False


@admin_required
def add_book_db(book_data):
    #Insert a new book record into the books table.
    book_name = book_data.get("book_name")
    author = book_data.get("author")
    isbn = book_data.get("isbn")
    total_copies = book_data.get("total_copies", 1)
    available_copies = book_data.get("available_copies", total_copies)
    if not book_name or not author or not isbn:
        return None
    book = (book_name, author, isbn, total_copies, available_copies)
    try:
        cursor.execute(
            '''
            INSERT INTO books (title, author, isbn, total_copies, available_copies)
            VALUES (?, ?, ?, ?, ?)
            ''',
            book
        )
        conn.commit()
        print(f"Book {book_name} is added Successfully")
        return True
    except Exception as e:
        conn.rollback()
        print(f"An error occurred while saving book: {e}")
        return False


def view_all_books_db():
    #Return all books from the books table.
    try:
        cursor.execute(
            '''
            SELECT * FROM books
            '''
        )
        books = cursor.fetchall()
        return books
    except Exception as e:
        print(f"An error occurred: {e}")
        return False


@admin_required
def update_book_db(data, key, status):
    #Update selected fields of an existing book by book_id or ISBN.
    condition = "book_id" if status else "isbn"
    # Keep 0 values, ignore only None or empty strings
    updates = {k: v for k, v in data.items() if v is not None and v != ""}
    if not updates:
        return None
    keys = ", ".join(f"{k} = ?" for k in updates.keys())
    values = list(updates.values()) + [key]
    try:
        if is_book_exists_db(key):
            cursor.execute(
                f'''
                UPDATE books SET {keys} WHERE {condition} = ?
                ''',
                values
            )
            conn.commit()
            print("Book Updated Successfully")
            return True
        else:
            print("No Book updated")
            return False
    except Exception as e:
        conn.rollback()
        print(f"An error occurred while updating book db: {e}")
        return False


@admin_required
def delete_book_db(key, status):
    #Delete a book record by book_id or ISBN.
    try:
        if not key:
            return None
        condition = "book_id" if status else "isbn"
        if is_book_exists_db(key):
            cursor.execute(
                f'''
                DELETE FROM books WHERE {condition} = ?
                ''',
                (key,)
            )
            conn.commit()
            print("Book Deleted Successfully")
            return True
        else:
            print("Failed Delete as no book exists")
            return False
    except Exception as e:
        conn.rollback()
        print(f"An error occurred while deleting book db: {e}")
        return False


def search_book_db(title="", author="", isbn=""):
    #Search books using partial matching on title, author, or ISBN.
    filters = {
        "title": title,
        "author": author,
        "isbn": isbn,
    }
    active = {k: v for k, v in filters.items() if v}

    if not active:
        return []

    where_clause = " OR ".join(f"{k} LIKE ?" for k in active.keys())
    values = tuple(f"%{v}%" for v in active.values())

    try:
        cursor.execute(f"SELECT * FROM books WHERE {where_clause}", values)
        return cursor.fetchall()
    except Exception as e:
        print(f"Error searching books: {e}")
        return []
