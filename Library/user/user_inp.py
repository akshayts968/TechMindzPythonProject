from user.user_db import view_all_members_db


def view_all_members():
    #Display all registered members.
    all_members = view_all_members_db()
    if all_members:
        print("The Member Records")
        print(all_members)
    else:
        print("NO Member RECORDS")
