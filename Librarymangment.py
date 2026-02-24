class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True


class Library:
    def __init__(self):
        self.books = []

    def add_book(self):
        title = input("Enter title: ")
        author = input("Enter author: ")
        self.books.append(Book(title, author))
        print("✅ Book added successfully!")

    def borrow_book(self, title):
        for b in self.books:
            if b.title == title and b.available:
                b.available = False
                print(f"📘 '{b.title}' borrowed successfully.")
                return
        print("❌ Book not available or already borrowed.")

    def return_book(self, title):
        for b in self.books:
            if b.title == title and not b.available:
                b.available = True
                print(f"📗 '{b.title}' returned successfully.")
                return
        print("❌ Invalid return — book not borrowed or doesn’t exist.")

    def display_books(self):
        if not self.books:
            print("No books in the library yet.")
            return
        print("\n--- Library Books ---")
        for b in self.books:
            status = "Available" if b.available else "Borrowed"
            print(f"Title: {b.title}, Author: {b.author}, Status: {status}")


# Main Program
lib = Library()

while True:
    print("\n1. Add Book")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4. Display All Books")
    print("5. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        lib.add_book()
    elif ch == 2:
        lib.borrow_book(input("Enter book title to borrow: "))
    elif ch == 3:
        lib.return_book(input("Enter book title to return: "))
    elif ch == 4:
        lib.display_books()
    elif ch == 5:
        print("Exiting... 📚")
        break
    else:
        print("Invalid choice! Please try again.")
