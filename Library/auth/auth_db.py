import sqlite3
import author
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

def admin_required(func):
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
    def wrapper(*args, **kwargs):
        user = author.current_user

        if not user:
            print("Access denied: Please log in first.")
            return None

        role = user[2]
    
        if role not in ["admin","member"]:
            print("Access denied: Invalid user role.")
            return None
        return func(*args, **kwargs)

    return wrapper


def registrationdb(userdata):
    username = userdata.get("username").strip()
    password = userdata.get("password").strip()
    if not username or not password:
            return None
    role = "member"
    try:
        cursor.execute('''
        INSERT INTO users (username,password,role)
        VALUES
        (?,?,?)
        ''',(username,password,role))
        conn.commit()
        print(f"{role} created Successfully")
        return True
    except Exception as e:
        conn.rollback()
        print("An error occured in Registration DataBase")
        return False

def logindb(userdata):
    username = userdata.get('username')
    password = userdata.get('password')
    if not username or not password:
        return None
    try:
        cursor.execute('''
        SELECT user_id,username,role,created_at FROM users WHERE username = ? AND password = ?
        ''',(username, password))
        return cursor.fetchone()
    except Exception as e:
        print(f"Error Occured in Login DataBase {e}")
        return False


@login_required    
def logout():
    author.current_user = None
    print("Logged out successfully.")



