import sqlite3
from auth.auth_db import admin_required

conn = sqlite3.connect("library.db")
cursor = conn.cursor()
cursor.execute("PRAGMA foreign_keys = ON")


@admin_required
def view_all_members_db():
    #Return all users with role 'member', or False if none exist
    try:
        cursor.execute(
            '''
            SELECT * FROM users WHERE role = "member"
            '''
        )
        all_members = cursor.fetchall()
        if all_members:
            return all_members
        return False
    except Exception:
        return False
