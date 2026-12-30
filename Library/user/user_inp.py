from user.user_db import view_all_members_db

from auth.auth_db import admin_required

@admin_required
def view_all_members():
    #Display all registered members.
    all_members = view_all_members_db()
    if all_members:
        print("\nALL MEMBERS")
        print("-" * 60)
        for m in all_members:
            print(f"User ID: {m[0]} | Username: {m[1]} | Role: {m[3]} | Joined: {m[4]}")
        print("-" * 60)
    else:
        print("NO Member RECORDS")
