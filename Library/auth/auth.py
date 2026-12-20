from auth.auth_db import registrationdb,logindb
import author 
def registration():
    userdata = {}
    while True:
        username = ""
        password = ""
        while not username:
            username = input("Enter your Username").strip()
            if not username:
                print("Username is empty")
        while not password:
            password = input("Enter your Password").strip()
            if not password:
                print("Password is empty")
        userdata["username"] = username
        userdata["password"] = password
        # status = registration(userdata)
        if not registrationdb(userdata):
            print("Username already in use")
        else:
            break



def login():
    userdata = {}
    while True:
        username = ""
        password = ""
        while not username:
            username = input("Enter your Username").strip()
            if not username:
                print("Username is empty")
        while not password:
            password = input("Enter your Password").strip()
            if not password:
                print("Password is empty")
        userdata["username"] = username
        userdata["password"] = password
        # status = registration(userdata)
        status = logindb(userdata)
        if status:
            print(f"Login successful! Welcome, {username}.")
            author.current_user = status
            break
        elif status == None:
            pass
        else:
            print("Invalid username or password. Please try again.")
