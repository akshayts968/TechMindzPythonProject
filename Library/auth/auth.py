from auth.auth_db import registrationdb, logindb
import author


def registration():
    #Prompt the user for credentials and register a new member account.
    userdata = {}
    while True:
        username = ""
        password = ""
        while not username:
            username = input("Enter your Username: ").strip()
            if not username:
                print("Username is empty")
        while not password:
            password = input("Enter your Password: ").strip()
            if not password:
                print("Password is empty")
        userdata["username"] = username
        userdata["password"] = password
        if not registrationdb(userdata):
            print("Username already in use")
        else:
            break


def login():
    #Prompt the user for credentials and store the logged-in user.
    userdata = {}
    while True:
        username = ""
        password = ""
        while not username:
            username = input("Enter your Username: ").strip()
            if not username:
                print("Username is empty")
        while not password:
            password = input("Enter your Password: ").strip()
            if not password:
                print("Password is empty")
        userdata["username"] = username
        userdata["password"] = password
        status = logindb(userdata)
        if status:
            print(f"Login successful! Welcome, {username}.")
            author.current_user = status
            break
        elif status is None:
            print("Invalid username or password. Please try again.")
        else:
            print("Invalid username or password. Please try again.")
