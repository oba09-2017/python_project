from logic2 import Book, Library 
print("Choose a book from the library")
print(
    "Options"
    "1. add_book"
    "2. borrow_book"
    "3. return_book"
    "4. search_book"
    "5. print_available_books"
    "6. print_borrowed_books"
    "7. print_all_books"
)

# Create library
library = Library("School Library")

# Preload some books
library.add_book(Book("Python Basics", "John Smith"))
library.add_book(Book("Data Science 101", "Alice Brown"))
library.add_book(Book("everything about animals", "Nat Geo"))
library.add_book(Book("AI Fundamentals", "Sara Green"))
library.add_book(Book("Web Development", "Mike Black"))
library.add_book(Book("Guess How much i love you", "oba"))
library.add_book(Book("Whatever next", "oba"))

# MENU SYSTEM
while True:
    print("\n===== Library Menu =====")
    print("1. Add Book")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4. Search Book")
    print("5. Show Available Books")
    print("6. Show Borrowed Books")
    print("7. Show All Books")
    print("8. Exit")

    choice = input("Enter your choice (1-8): ")

    if choice == "1":
        name = input("Enter book name: ")
        author = input("Enter author: ")
        library.add_book(Book(name, author))

    elif choice == "2":
        name = input("Enter book name: ")
        student = input("Enter your name: ")
        library.borrow_book(name, student)

    elif choice == "3":
        name = input("Enter book name: ")
        library.return_book(name)

    elif choice == "4":
        keyword = input("Enter title or author to search: ")
        library.search_book(keyword)

    elif choice == "5":
        library.print_available_books()

    elif choice == "6":
        library.print_borrowed_books()

    elif choice == "7":
        library.print_all_books()

    elif choice == "8":
        print("Exiting system...")
        break

    else:
        print("Invalid choice, try again!")



  