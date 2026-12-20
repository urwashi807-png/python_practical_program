# OOP Library Management System

from datetime import datetime, timedelta


# Book Class
class Book:

    def __init__(self, isbn, title, author):

        if not Book.validate_isbn(isbn):
            raise ValueError("Invalid ISBN!")

        self.isbn = isbn
        self.title = title
        self.author = author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):

        return isbn.isdigit() and len(isbn) in (10, 13)

    def display_info(self):

        print("\nISBN:", self.isbn)
        print("Title:", self.title)
        print("Author:", self.author)

        if self.available:
            print("Status: Available")
        else:
            print("Status: Borrowed")


# Member Class
class Member:

    def __init__(self, member_id, name):

        self.member_id = member_id
        self.name = name
        self.borrowed_books = []
        self.fine_balance = 0

    def display_info(self):

        print("\nMember ID:", self.member_id)
        print("Name:", self.name)
        print("Borrowed Books:", len(self.borrowed_books))
        print("Fine Balance:", self.fine_balance)


# Library Class
class Library:

    DEFAULT_LOAN_DAYS = 14
    MAX_BOOKS = 3
    FINE_PER_DAY = 5

    def __init__(self):

        self.catalog = {}
        self.members = {}
        self.transactions = []

    @classmethod
    def set_loan_days(cls, days):

        if days > 0:
            cls.DEFAULT_LOAN_DAYS = days

    def add_book(self, book):

        self.catalog[book.isbn] = book

        print("Book Added Successfully!")

    def add_member(self, member):

        self.members[member.member_id] = member

        print("Member Added Successfully!")

    def search_book(self, keyword):

        found = False

        for book in self.catalog.values():

            if (keyword.lower() in book.title.lower()
                    or keyword.lower() in book.author.lower()):

                book.display_info()
                found = True

        if not found:
            print("Book Not Found!")

    def issue_book(self, member_id, isbn):

        if member_id not in self.members:
            print("Member Not Found!")
            return

        if isbn not in self.catalog:
            print("Book Not Found!")
            return

        member = self.members[member_id]
        book = self.catalog[isbn]

        if not book.available:
            print("Sorry! Book is Not Available.")
            return

        if len(member.borrowed_books) >= self.MAX_BOOKS:
            print("Borrowing Limit Reached!")
            return

        book.available = False

        due_date = datetime.now() + timedelta(
            days=self.DEFAULT_LOAN_DAYS
        )

        member.borrowed_books.append({
            "book": book,
            "due_date": due_date
        })

        self.transactions.append(
            f"ISSUED: {book.title} to {member.name}"
        )

        print("Book Issued Successfully!")
        print("Due Date:", due_date.strftime("%d-%m-%Y"))

    def return_book(self, member_id, isbn):

        if member_id not in self.members:
            print("Member Not Found!")
            return

        member = self.members[member_id]

        for record in member.borrowed_books:

            book = record["book"]

            if book.isbn == isbn:

                today = datetime.now()
                due_date = record["due_date"]

                late_days = max(0, (today.date() - due_date.date()).days)

                fine = late_days * self.FINE_PER_DAY

                member.fine_balance += fine

                book.available = True

                member.borrowed_books.remove(record)

                self.transactions.append(
                    f"RETURNED: {book.title} by {member.name}"
                )

                print("Book Returned Successfully!")
                print("Late Days:", late_days)
                print("Fine Amount: ₹", fine)

                return

        print("This Book Was Not Borrowed by Member!")

    def show_transactions(self):

        print("\n===== TRANSACTION HISTORY =====")

        for transaction in self.transactions:

            print(transaction)


# Main Menu

library = Library()

while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")

    print("1. Add Book")
    print("2. Add Member")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Display Transactions")
    print("7. Set Loan Days")
    print("8. Exit")

    try:

        choice = int(input("Enter your choice: "))

    except ValueError:

        print("Please Enter a Valid Number!")
        continue

    if choice == 1:

        try:

            isbn = input("Enter ISBN: ")
            title = input("Enter Book Title: ")
            author = input("Enter Author Name: ")

            book = Book(isbn, title, author)

            library.add_book(book)

        except ValueError as e:

            print("Error:", e)

    elif choice == 2:

        member_id = input("Enter Member ID: ")
        name = input("Enter Member Name: ")

        member = Member(member_id, name)

        library.add_member(member)

    elif choice == 3:

        keyword = input("Enter Title or Author: ")

        library.search_book(keyword)

    elif choice == 4:

        member_id = input("Enter Member ID: ")
        isbn = input("Enter ISBN: ")

        library.issue_book(member_id, isbn)

    elif choice == 5:

        member_id = input("Enter Member ID: ")
        isbn = input("Enter ISBN: ")

        library.return_book(member_id, isbn)

    elif choice == 6:

        library.show_transactions()

    elif choice == 7:

        days = int(input("Enter Default Loan Days: "))

        Library.set_loan_days(days)

        print("Loan Days Updated Successfully!")

    elif choice == 8:

        print("Thank You! Library System Closed.")
        break

    else:

        print("Invalid Choice!")