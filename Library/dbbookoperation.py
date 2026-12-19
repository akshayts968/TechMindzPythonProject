import sqlite3
conn = sqlite3.connect("library.db")
cursor = conn.cursor()


def addBook(data):
    book_name = data.get("book_name")
    author = data.get("author")
    isbn = data.get("isbn")
    total_copies = data.get("total_copies",1)
    available_copies = data.get("available_copies",total_copies)
    if not book_name or not author or not isbn:
            return None
    book = (book_name,author,isbn,total_copies,available_copies)
    try:
        cursor.execute('''
        INSERT INTO users (title,author,isbn,total_copies,available_copies)
        VALUES
        (?,?,?,?,?)
        ''',book)
        conn.commit()
        print(f"Book {book_name} is added Successfully")
        return True
    except Exception as e:
        print("An error occured in Registration DataBase")
        return False
