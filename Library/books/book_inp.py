from books.book_db import add_book_db,view_all_books_db,update_book_db,is_book_exists_db,delete_book_db,search_book_db


def is_greater_than_zero(data):
    if data.isdigit() and int(data) > 0:
        return True
    print("Enter an Integer Greater than 0") 
    return False

def final_check():
    while True:
        final_check = input("Are you sure\n1.Yes\n2.No\n")
        if final_check == "1":
            return True
        elif final_check == "2":
            return False
        else:
            print("Entered Wrong Choice")



def add_book():
    while True:
        book_name = ""
        author = ""
        isbn = ""
        total_copies = ""
        available_copies = ""
        while not book_name:
            book_name = input("Enter Book name: ")
        while not author:
            author = input("Enter Author name: ")
        while not isbn:
            isbn = input("Enter ISBN code: ")
        while not total_copies:
            total_copies = input("Enter the no. of copies: ")
            status = is_greater_than_zero(total_copies)
            if status:
                total_copies = int(total_copies) 
            else:
                total_copies = ""
        while not available_copies:
            available_copies = input("Enter the no. of available copies: ")           
            status = is_greater_than_zero(available_copies)
            if status:
                available_copies = int(available_copies)
            else:
                available_copies = ""
        book = {
            "book_name":book_name,
            "author":author,
            "isbn":isbn,
            "total_copies":total_copies,
            "available_copies":available_copies
        }
        status = add_book_db(book)
        if status:
            break
        elif status == None:
            print("Data has no value for Book")
        else:
            pass



def view_all_books():
    books = view_all_books_db()
    if books:
        print("ALL BOOKS")
        print(books)
    else:
        print("No Books in the Library")







def update_book():
    while True:
        key = ""
        while not key:
            key = input("Enter the Book id or ISBN: ").strip()
        status = is_greater_than_zero(key)
        is_book_exist = is_book_exists_db(key)
        if is_book_exist:
            title = ""
            author = ""
            isbn = ""
            total_copies = ""
            # available_copies = ""
            choice = input("""Enter your Choice\n
                                1.Update Title\n
                                2.Change Author\n
                                3.Change ISBN\n
                                4.Update No.of Copy\n
                                5.Update No.of Available Copy \n
                                6.Save\n
                                7.Clear\n""")
            if choice == "1":
                while not title:
                    title = input("Enter new value for Title").strip()
            if choice == "2":
                while not author:
                    author = input("Enter new value for Author").strip()
            if choice == "3":
                while not isbn:
                    isbn = input("Enter new value for ISBN").strip()
            if choice == "4":
                while not total_copies:
                    total_copies = input("Update Total Copies").strip()
            if choice == "5":
                print("NOT Able to update available copies")
            #     while not available_copies:
            #         available_copies = input("Update Available Copies").strip()
            if choice =="6":
                confirmed  = final_check()
                if confirmed :
                    book = {
                                "title":title,
                                "author":author,
                                "isbn":isbn,
                                "total_copies":total_copies,
                            }
                    update_book_db(book,key,status)
                elif confirmed  == None:
                    pass
                else:
                    continue
        else:
            print("Given Book id or ISBN is incorrect")
            continue



def delete_book():
    while True:
        key = ""
        while not key:
            key = input("Enter the Book id or ISBN: ").strip()
        status = is_greater_than_zero(key)
        is_book_exist = is_book_exists_db(key)
        if is_book_exist:
            md_status = delete_book_db(key,status)
            if md_status:
                break
            elif md_status == None:
                pass
            else:
                continue
        else:
            print(f"You entered a Wrong {'Id' if status else 'ISBN'}")



def search_book():
    while True:
        choice = input("Search Book by:\n1. Title\n2. Author\n3. ISBN\n4. Exist\nEnter your choice: ").strip()
        title = ""
        author = ""
        isbn = ""
        books = ""
        if choice == '1':
            while not title:
                title = input("Enter book title: ").strip()
            books = search_book_db(title=title)
        elif choice == '2':
            while not author:
                author = input("Enter author name: ").strip()
            books = search_book_db(author=author)
        elif choice == '3':
            while not isbn:
                isbn = input("Enter ISBN: ").strip()
            books = search_book_db(isbn=isbn)
        elif choice == '4':
            print("Search Cancelled")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")
            continue

        if not books:
            print("No books found matching your search.")
            continue

        print(f"\nFound {len(books)} book(s):")
        for book in books:
            print(book)