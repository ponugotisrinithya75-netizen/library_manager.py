import json
import os

# ---------- Book Class ----------
class Book:
    def __init__(self, book_id, title, author, issued=False):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.issued = issued

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "issued": self.issued
        }


# ---------- Library Class ----------
class Library:
    def __init__(self, filename="library_data.json"):
        self.filename = filename
        self.books = {}
        self.load_data()

    # Load data from file
    def load_data(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                data = json.load(file)
                for book in data:
                    self.books[book["book_id"]] = Book(
                        book["book_id"],
                        book["title"],
                        book["author"],
                        book["issued"]
                    )

    # Save data to file
    def save_data(self):
        with open(self.filename, "w") as file:
            json.dump([book.to_dict() for book in self.books.values()], file, indent=4)

    # Add Book
    def add_book(self):
        book_id = input("Enter Book ID: ")
        if book_id in self.books:
            print("Book ID already exists!")
            return

        title = input("Enter Title: ")
        author = input("Enter Author: ")

        self.books[book_id] = Book(book_id, title, author)
        self.save_data()
        print("Book added successfully!")

    # Search Book
    def search_book(self):
        keyword = input("Enter title/author to search: ").lower()
        found = False

        for book in self.books.values():
            if keyword in book.title.lower() or keyword in book.author.lower():
                self.display_book(book)
                found = True

        if not found:
            print("No matching books found.")

    # Issue Book
    def issue_book(self):
        book_id = input("Enter Book ID to issue: ")
        if book_id in self.books:
            if self.books[book_id].issued:
                print("Book already issued!")
            else:
                self.books[book_id].issued = True
                self.save_data()
                print("Book issued successfully!")
        else:
            print("Book not found!")

    # Return Book
    def return_book(self):
        book_id = input("Enter Book ID to return: ")
        if book_id in self.books:
            if not self.books[book_id].issued:
                print("Book was not issued!")
            else:
                self.books[book_id].issued = False
                self.save_data()
                print("Book returned successfully!")
        else:
            print("Book not found!")

    # Display single book
    def display_book(self, book):
        status = "Issued" if book.issued else "Available"
        print(f"\nID: {book.book_id}")
        print(f"Title: {book.title}")
        print(f"Author: {book.author}")
        print(f"Status: {status}")

    # Report
    def report(self):
        total = len(self.books)
        issued = sum(1 for book in self.books.values() if book.issued)

        print("\n--- Library Report ---")
        print(f"Total Books: {total}")
        print(f"Issued Books: {issued}")
        print(f"Available Books: {total - issued}")


# ---------- Main Program ----------
def main():
    library = Library()

    while True:
        print("\n===== Library Menu =====")
        print("1. Add Book")
        print("2. Search Book")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Report")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            library.add_book()
        elif choice == "2":
            library.search_book()
        elif choice == "3":
            library.issue_book()
        elif choice == "4":
            library.return_book()
        elif choice == "5":
            library.report()
        elif choice == "6":
            print("Exiting... Data saved!")
            break
        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()