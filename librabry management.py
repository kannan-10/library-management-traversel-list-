class Book:
    def __init__(self, isbn, title, author):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.next = None


class Library:
    def __init__(self):
        self.head = None

    # Add Book
    def add_book(self, isbn, title, author):
        new_book = Book(isbn, title, author)
        new_book.next = self.head
        self.head = new_book
        print("Book added successfully!\n")

    # Display Books
    def display_books(self):
        if not self.head:
            print("Library is empty!\n")
            return

        current = self.head
        print("\n----- Library Books -----")
        while current:
            print(f"ISBN: {current.isbn}, Title: {current.title}, Author: {current.author}")
            current = current.next
        print()

    # Search Book
    def search_book(self, isbn):
        current = self.head
        while current:
            if current.isbn == isbn:
                print("Book Found!")
                print(f"ISBN: {current.isbn}, Title: {current.title}, Author: {current.author}\n")
                return
            current = current.next
        print("Book not found!\n")

    # Delete Book
    def delete_book(self, isbn):
        current = self.head
        prev = None

        while current:
            if current.isbn == isbn:
                if prev:
                    prev.next = current.next
                else:
                    self.head = current.next
                print("Book deleted successfully!\n")
                return
            prev = current
            current = current.next

        print("Book not found! Cannot delete.\n")

    # Update Book Details
    def update_book(self, isbn):
        current = self.head
        while current:
            if current.isbn == isbn:
                new_title = input("Enter new title: ")
                new_author = input("Enter new author: ")
                current.title = new_title
                current.author = new_author
                print("Book updated successfully!\n")
                return
            current = current.next
        print("Book not found!\n")


# ---------------- Main Menu ---------------- #
library = Library()

while True:
    print("===== Library Management System =====")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Update Book")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        isbn = input("Enter ISBN: ")
        title = input("Enter Title: ")
        author = input("Enter Author: ")
        library.add_book(isbn, title, author)

    elif choice == "2":
        library.display_books()

    elif choice == "3":
        isbn = input("Enter ISBN to search: ")
        library.search_book(isbn)

    elif choice == "4":
        isbn = input("Enter ISBN to delete: ")
        library.delete_book(isbn)

    elif choice == "5":
        isbn = input("Enter ISBN to update: ")
        library.update_book(isbn)

    elif choice == "6":
        print("Exiting... Thank you!")
        break

    else:
        print("Invalid choice! Try again.\n")
