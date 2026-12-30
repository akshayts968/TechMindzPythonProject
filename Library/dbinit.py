import sqlite3


def init_db():
    """Initialize the SQLite database and create tables if they do not exist."""
    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON")

    # Users table storing admin and member accounts
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRIMARY KEY AUTOINCREMENT,
        username VARCHAR(20) UNIQUE NOT NULL,
        password TEXT NOT NULL,
        role VARCHAR(8) NOT NULL CHECK(role IN ('admin', 'member')),
        created_at TEXT DEFAULT CURRENT_DATE
    )
    ''')

    # Books table with copy count checks
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        book_id INTEGER PRIMARY KEY AUTOINCREMENT,
        title VARCHAR(20) NOT NULL,
        author VARCHAR(20) NOT NULL,
        isbn TEXT UNIQUE NOT NULL,
        total_copies INTEGER NOT NULL CHECK(total_copies >= 0),
        available_copies INTEGER NOT NULL CHECK(available_copies >= 0 AND available_copies <= total_copies)
    )
    """)

    # Borrow records linking users and books
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS borrow_records (
        record_id INTEGER PRIMARY KEY AUTOINCREMENT,
        borrow_date TEXT DEFAULT CURRENT_DATE,
        due_date TEXT DEFAULT (DATE('now', '+7 days')),
        return_date TEXT,
        status TEXT NOT NULL DEFAULT 'borrowed' CHECK(status IN ('borrowed', 'returned')),
        user_id INTEGER NOT NULL,
        book_id INTEGER NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users(user_id),
        FOREIGN KEY (book_id) REFERENCES books(book_id)
    )
    """)

    # Create admin if not
    cursor.execute("SELECT * FROM users WHERE username = 'admin'")
    if cursor.fetchone() is None:
        cursor.execute("INSERT INTO users (username, password, role) VALUES ('admin', 'admin123', 'admin')")

    conn.commit()
    conn.close()


if __name__ == "__main__":
    init_db()
