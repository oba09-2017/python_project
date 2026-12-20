

class Book:
    def __init__(self, name, author):
        self.name = name
        self.author = author
        self.is_borrowed = False # helps to track whether the book has been borrowed or is available
        self.borrowed_by = None


    def __repr__(self):
        return f"{self.name}"

    def check_is_borrowed(self):
        status = f"Borrowed by {self.borrowed_by}" if self.is_borrowed else "Available"
        return f"{self.name} by {self.author} - {status}"
    
    def borrow_book(self, book, student_name):

        if self.name != book.name:
            print(f"Book '{book.name}' not found")
            return

        if book.is_borrowed:
            print(f"'{book.name}' is already borrowed")

        self.is_borrowed = True
        self.borrowed_by = student_name
        print(f"Book borrowed by {student_name}")
        

    def return_book(self, book):

        if self.name != book.name:
            print(f"Book '{book.name}' not found")
            return
        
        if book.is_borrowed == False:
            print(f"{book.name} was not borrowed")

        self.is_borrowed = False
        self.borrowed_by = None
    
    

class Library:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Book '{book.name}' added to library")

    def search_book(self, keyword):
        print(f"Search results for '{keyword}':")
        found = False
        for book in self.books:
            found = (keyword.lower() in book.name.lower()) or (keyword.lower() in book.author.lower())
            
            if not found:
                print("No books found")

    def print_available_books(self):
        print("Available books:")
        for book in self.books:
            if book.borrowed_by is None:
                print(book)
                return
            
        print("no available books")

    def print_borrowed_books(self):
        print("Borrowed books:")
        for book in self.books:
            if book.borrowed_by is not None:
                print(book)
                return

    print("no borrwed books")

    def print_all_books(self):
        print("All books in library:")
        for book in self.books:
            print(book)
