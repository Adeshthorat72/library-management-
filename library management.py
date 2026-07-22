class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_issued = False


class Patron:
    def __init__(self, patron_id, name):
        self.patron_id = patron_id
        self.name = name
        self.borrowed = []


class Library:
    def __init__(self):
        self.books = []
        self.patrons = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Book '{book.title}' added successfully.")

    def register_patron(self, patron):
        self.patrons.append(patron)
        print(f"Patron '{patron.name}' registered successfully.")

    def find_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                return book
        return None

    def find_patron(self, patron_id):
        for patron in self.patrons:
            if patron.patron_id == patron_id:
                return patron
        return None

    def issue_book(self, book_id, patron_id):
        book = self.find_book(book_id)
        patron = self.find_patron(patron_id)

        if book and patron:
            if not book.is_issued:
                book.is_issued = True
                patron.borrowed.append(book.title)
                print(f"'{book.title}' issued to {patron.name}.")
            else:
                print("Book is already issued.")
        else:
            print("Book or Patron not found.")

    def return_book(self, book_id, patron_id):
        book = self.find_book(book_id)
        patron = self.find_patron(patron_id)

        if book and patron:
            if book.title in patron.borrowed:
                book.is_issued = False
                patron.borrowed.remove(book.title)
                print(f"'{book.title}' returned successfully.")
            else:
                print("This patron has not borrowed the book.")
        else:
            print("Book or Patron not found.")

    def show_books(self):
        print("\nLibrary Books")
        for book in self.books:
            status = "Available" if not book.is_issued else "Issued"
            print(f"{book.book_id} - {book.title} by {book.author} ({status})")


# Driver Code
library = Library()

library.add_book(Book(1, "Python Basics", "John Smith"))
library.add_book(Book(2, "Data Structures", "Alice Brown"))
library.add_book(Book(3, "Machine Learning", "Andrew Ng"))

library.register_patron(Patron(101, "Rahul"))
library.register_patron(Patron(102, "Sneha"))

library.show_books()

library.issue_book(1, 101)
library.issue_book(2, 102)

library.show_books()

library.return_book(1, 101)

library.show_books()