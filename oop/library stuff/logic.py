class Book:
    def __init__(self, name, author):
        self.name = name
        self.author = author
        self.borrowed_by = None

    def is_borrowed_book_(self):
        status = f"Borrowed by {self.borrowed_by}" if self.borrowed_by else "Available" # it shows the pers
        return f"{self.name} by {self.author} - {status}"


class Library:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Book '{book.name}' added to library")

    def borrow_book(self, book_name, student_name):
        for book in self.books:
            if book.name == book_name:
                if book.borrowed_by is None:
                    book.borrowed_by = student_name
                    print(f"{student_name} borrowed '{book_name}'")
                else:
                    print(f"'{book_name}' is already borrowed")
                return
        print(f"Book '{book_name}' not found")
      

    def return_book(self, book_name):
        for book in self.books:
            if book.name == book_name:
                if book.borrowed_by:
                    print(f"'{book_name}' returned by {book.borrowed_by}")
                    book.borrowed_by = None
                else:
                    print(f"'{book_name}' was not borrowed")
                return
        print(f"Book '{book_name}' not found")

    def search_book(self, keyword):
        print(f"Search results for '{keyword}':")
        found = False
        for book in self.books:
            if keyword.lower() in book.name.lower() or keyword.lower() in book.author.lower():
                print(book)
                found = True
        if not found:
            print("No books found")

    def print_available_books(self):
        print("Available books:")
        for book in self.books:
            if book.borrowed_by is None:
                print(book)

    def print_borrowed_books(self):
        print("Borrowed books:")
        for book in self.books:
            if book.borrowed_by is not None:
                print(book)

    def print_all_books(self):
        print("All books in library:")
        for book in self.books:
            print(book)