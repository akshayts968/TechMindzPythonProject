from dboperation import registrationdb,logindb
import author 
def registration():
    userdata = {}
    while True:
        username = ""
        password = ""
        while not username:
            username = input("Enter your Username")
            if not username:
                print("Username is empty")
        while not password:
            password = input("Enter your Password")
            if not password:
                print("Password is empty")
        userdata["username"] = username
        userdata["password"] = password
        # status = registration(userdata)
        if not registration(userdata):
            print("Username already in use")
        else:
            break



def login():
    userdata = {}
    while True:
        username = ""
        password = ""
        while not username:
            username = input("Enter your Username")
            if not username:
                print("Username is empty")
        while not password:
            password = input("Enter your Password")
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


        
def main():
    while True:
        print("LIBRARY MANAGEMENT SYSTEM")
        choice = input("Enter your Choice\n1.Register\n2.Login\n3.Exit\n")
        if choice == '1':
            registration()
        elif choice == '2':
            login()
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

    if author.current_user:
        while True:
            choice = ""
            if author.current_user.get("role") == "admin":
                print("Admin Menu (Logged in as: admin)")
                choice = input("Enter your choice\n1.Add Book\n2.View All Books\n3.Update Book\n4.Delete Book\n5.View All Borrow Records\n6.View All Memebrs\n7.Browse All Books\n8.Search Books\n9.Logout")
                if choice == "1":
                    pass
            elif author.current_user.get("role") == "member":
                choice = input("Enter your Choice\n1.Browse All Books\n2.Search Books\n3.Borrow a Book\n4.Return a Book\n5.My Borrow History\n6.Logout\n")
