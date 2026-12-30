import sqlite3
import author

conn = sqlite3.connect("library.db")
cursor = conn.cursor()
cursor.execute("PRAGMA foreign_keys = ON")


def admin_required(func):
    #Decorator that restricts access to logged-in admin users.
    def wrapper(*args, **kwargs):
        user = author.current_user
        if not user:
            print("Access denied: Please log in first.")
            return None
        role = user[2]
        if role != "admin":
            print("Access denied: Admin privileges required.")
            return None
        return func(*args, **kwargs)

    return wrapper


def login_required(func):
    #Decorator that restricts access to logged-in users.
    def wrapper(*args, **kwargs):
        user = author.current_user
        if not user:
            print("Access denied: Please log in first.")
            return None
        role = user[2]
        if role not in ["admin", "member"]:
            print("Access denied: Invalid user role.")
            return None
        return func(*args, **kwargs)

    return wrapper


def registrationdb(userdata):
    #Insert a new member account into the users table.
    username = userdata.get("username", "").strip()
    password = userdata.get("password", "").strip()
    if not username or not password:
        return None
    role = "member"
    try:
        cursor.execute(
            '''
            INSERT INTO users (username, password, role)
            VALUES (?, ?, ?)
            ''',
            (username, password, role)
        )
        conn.commit()
        print(f"{role} created Successfully")
        return True
    except Exception:
        # Roll back so the connection does not keep a lock on error
        conn.rollback()
        print("An error occurred in Registration DataBase")
        return False


def logindb(userdata):
    #Fetch a user record matching the given username and password.
    username = userdata.get('username')
    password = userdata.get('password')
    if not username or not password:
        return None
    try:
        cursor.execute(
            '''
            SELECT user_id, username, role, created_at FROM users WHERE username = ? AND password = ?
            ''',
            (username, password)
        )
        return cursor.fetchone()
    except Exception as e:
        print(f"Error occurred in Login DataBase {e}")
        return False


@login_required
def logout():
    #Clear the currently logged-in user session.
    author.current_user = None
    print("Logged out successfully.")
