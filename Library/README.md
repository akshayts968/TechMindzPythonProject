# Library Management System

A simple command-line Library Management System built with Python and SQLite for managing books, members, and borrow records.

## Key Features
- User registration, login, and role-based access (`admin` and `member`)
- Add, view, update, search, and delete books (by ID or ISBN)
- View all registered members and borrow records (admin)
- Borrow available books with automatic copy tracking (member)
- Persistent local storage using SQLite (`library.db`)

## Requirements
- Python 3.8 or higher
- Standard library only (`sqlite3` is built into Python)

## How to Run

1. Open a terminal in the project folder:
   ```bash
   cd Library
   ```

2. Initialize the database (run once):
   ```bash
   python dbinit.py
   ```

3. Start the application:
   ```bash
   python main.py
   ```

### Quick Menu Guide
- **Start Menu:** `1` Register | `2` Login | `3` Exit
- **Admin Menu:** `1` Add Book | `2` View All Books | `3` Update Book | `4` Delete Book | `5` View All Borrow Records | `6` View All Members | `7` Search Books | `8` Logout
- **Member Menu:** `1` Browse All Books | `2` Search Books | `3` Borrow a Book | `4` Return a Book *(coming soon)* | `5` My Borrow History *(coming soon)* | `6` Logout
