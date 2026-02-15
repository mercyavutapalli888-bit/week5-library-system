# Library Management System
# Week 5 – OOP Basics
# Name: Mercy Avutapalli

class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = True

    def borrow(self):
        if self.available:
            self.available = False
            return True
        return False

    def return_book(self):
        self.available = True

    def display_info(self):
        status = "Available" if self.available else "Borrowed"
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"ISBN: {self.isbn}")
        print(f"Status: {status}")
class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []

    def borrow_book(self, book):
        if book.available:
            book.borrow()
            self.borrowed_books.append(book)
            print(f"{self.name} borrowed '{book.title}'")
        else:
            print(f"'{book.title}' is not available")

    def return_book(self, book):
        if book in self.borrowed_books:
            book.return_book()
            self.borrowed_books.remove(book)
            print(f"{self.name} returned '{book.title}'")
        else:
            print(f"{self.name} did not borrow '{book.title}'")

    def display_info(self):
        print(f"Member Name: {self.name}")
        print(f"Member ID: {self.member_id}")
        print("Borrowed Books:")
        if not self.borrowed_books:
            print("  None")
        for book in self.borrowed_books:
            print(f"  - {book.title}")
class Library:
    def __init__(self):
        self.books = []
        self.members = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Book '{book.title}' added to library")

    def add_member(self, member):
        self.members.append(member)
        print(f"Member '{member.name}' registered")

    def find_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def find_member(self, member_id):
        for member in self.members:
            if member.member_id == member_id:
                return member
        return None

    def borrow_book(self, member_id, book_title):
        member = self.find_member(member_id)
        book = self.find_book(book_title)

        if not member:
            print("Member not found")
            return
        if not book:
            print("Book not found")
            return

        member.borrow_book(book)

    def return_book(self, member_id, book_title):
        member = self.find_member(member_id)
        book = self.find_book(book_title)

        if not member or not book:
            print("Invalid member or book")
            return

        member.return_book(book)
# -------------------------------
# MAIN PROGRAM (Testing OOP Logic)
# -------------------------------

if __name__ == "__main__":
    # Create library
    library = Library()

    # Create books
    book1 = Book("Python Basics", "John Smith", "ISBN001")
    book2 = Book("Data Science", "Jane Doe", "ISBN002")

    # Add books to library
    library.add_book(book1)
    library.add_book(book2)

    # Create members
    member1 = Member("Alice", "M001")
    member2 = Member("Bob", "M002")

    # Register members
    library.add_member(member1)
    library.add_member(member2)

    # Borrow and return books
    library.borrow_book("M001", "Python Basics")
    library.borrow_book("M002", "Data Science")

    print("\n--- BOOK STATUS ---")
    book1.display_info()
    print()
    book2.display_info()

    print("\n--- RETURN BOOK ---")
    library.return_book("M001", "Python Basics")

    print("\n--- FINAL STATUS ---")
    book1.display_info()
