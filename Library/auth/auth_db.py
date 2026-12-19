import sqlite3
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

def registrationdb(userdata):
    username = userdata.get("username")
    password = userdata.get("password")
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
        print("An error occured in Registration DataBase")
        return False

def logindb(userdata):
    username = userdata.get('username')
    password = userdata.get('password')
    if not username or not password:
        return None
    try:
        cursor.execute('''
        SELECT * FROM users WHERE username = ? AND password = ?
        ''',(username, password))
        return cursor.fetchone()
    except Exception as e:
        print(f"Error Occured in Login DataBase {e}")
        return False
    