import sqlite3
conn = sqlite3.connect("library.db")
cursor = conn.cursor()
def is_book_exists_db(key,*args,**kwargs):
    try:
        cursor.execute(
        f'''
        SELECT * FROM books WHERE book_id = ? or isbn = ?
        '''
        ,(key,key))
        book = cursor.fetchone()
        if book:
             return True
        return False
    except Exception as e:
            print(f"An error occured  {e}")
            return False

def add_book_db(book_data):
    book_name = book_data.get("book_name")
    author = book_data.get("author")
    isbn = book_data.get("isbn")
    total_copies = book_data.get("total_copies",1)
    available_copies = book_data.get("available_copies",total_copies)
    if not book_name or not author or not isbn:
            return None
    book = (book_name,author,isbn,total_copies,available_copies)
    try:
        cursor.execute('''
        INSERT INTO books (title,author,isbn,total_copies,available_copies)
        VALUES
        (?,?,?,?,?)
        ''',book)
        conn.commit()
        print(f"Book {book_name} is added Successfully")
        return True
    except Exception as e:
        conn.rollback()
        print(f"An error occured while book saving {e}")
        return False


def view_all_books_db():
    try:
        cursor.execute(
        '''
        SELECT * FROM books
        '''
        )
        books = cursor.fetchall()
        return books
    except Exception as e:
        print(f"An error occured  {e}")
        return False

def update_book_db(data,key,status):
    condition = "book_id" if status else "isbn"
    updates = {k:v for k,v in data.items() if v is not None and v != ""}
    if not updates:
         return None
    keys = ",".join(f"{key} = ?" for key in updates.keys())
    values = list(updates.values())+[key]
    try:
        if is_book_exists_db(key):
            cursor.execute(f'''
            UPDATE books SET {keys} WHERE {condition} = ?
            ''',values)
            print(f"Book Updated Successfully")
            conn.commit()
            return True
        else:
            print("No Book updated")
            return False
    except Exception as e:
        conn.rollback()
        print(f"An error occured while updating book db {e}")
        return False

def delete_book_db(key,status):
    try:
        if not key:
             return None
        condition = "book_id" if status else "isbn"
        if is_book_exists_db(key):
            cursor.execute(f'''
            DELETE FROM books  WHERE {condition} = ?
            ''',(key,))
            print(f"Book Deleted Successfully")
            conn.commit()
            return True
        else:
            print("Failed Delete as no book exist")
    except Exception as e:
        conn.rollback()
        print(f"An error occured while Deleting book db {e}")
        return False




def search_book_db(title="", author="", isbn=""):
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