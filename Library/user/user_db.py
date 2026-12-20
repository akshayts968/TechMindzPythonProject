import sqlite3
from auth.auth_db import admin_required
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

@admin_required
def view_all_members_db():
    try:
        cursor.execute(
        f'''
        SELECT * FROM users WHERE role = "member"
        '''
        )
        all_members = cursor.fetchall()
        if all_members:
                return all_members
        return False
    except Exception as e:
        pass