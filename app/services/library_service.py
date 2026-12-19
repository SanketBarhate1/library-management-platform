from datetime import datetime
from uuid import uuid4
from database.db import db


class LibraryService:

    @staticmethod
    def add_user(user_id, name, email, role="Student"):
        if not user_id or not name or not email:
            raise ValueError("User ID, name and email are required")

        if user_id in db.users:
            raise ValueError("User already exists")

        if role not in ["Student", "Faculty"]:
            raise ValueError("Invalid user role")

        user = {
            "user_id": user_id,
            "name": name,
            "email": email,
            "role": role,
            "active_loans": 0
        }

        db.users[user_id] = user
        return user

    @staticmethod
    def get_user(user_id):
        return db.users.get(user_id)

    @staticmethod
    def delete_user(user_id):
        user = db.users.get(user_id)

        if not user:
            raise ValueError("User not found")

        if user["active_loans"] > 0:
            raise ValueError("Cannot delete user with active book loans")

        del db.users[user_id]
        return True

    @staticmethod
    def add_book(book_id, title, author, isbn, total_copies=1):
        if not book_id or not title or not author:
            raise ValueError("Book ID, title and author are required")

        if book_id in db.books:
            raise ValueError("Book already exists")

        if total_copies < 1:
            raise ValueError("Total copies must be at least 1")

        book = {
            "book_id": book_id,
            "title": title,
            "author": author,
            "isbn": isbn,
            "total_copies": total_copies,
            "available_copies": total_copies
        }

        db.books[book_id] = book
        return book

    @staticmethod
    def search_books(query=""):
        query = query.lower()

        return [
            book for book in db.books.values()
            if query in book["title"].lower()
            or query in book["author"].lower()
            or query in book["book_id"].lower()
            or query in (book["isbn"] or "").lower()
        ]

    @staticmethod
    def borrow_book(user_id, book_id):
        user = db.users.get(user_id)
        book = db.books.get(book_id)

        if not user:
            raise ValueError("User not found")

        if not book:
            raise ValueError("Book not found")

        if book["available_copies"] <= 0:
            raise ValueError("Book is not available")

        quota = 3 if user["role"] == "Student" else 5

        if user["active_loans"] >= quota:
            raise ValueError("Borrowing quota exceeded")

        loan = {
            "loan_id": str(uuid4()),
            "user_id": user_id,
            "book_id": book_id,
            "borrow_date": datetime.now().isoformat(),
            "status": "ACTIVE"
        }

        db.loans.append(loan)
        book["available_copies"] -= 1
        user["active_loans"] += 1

        return loan

    @staticmethod
    def return_book(user_id, book_id):
        for loan in db.loans:
            if (
                loan["user_id"] == user_id
                and loan["book_id"] == book_id
                and loan["status"] == "ACTIVE"
            ):
                loan["status"] = "RETURNED"
                loan["return_date"] = datetime.now().isoformat()

                db.books[book_id]["available_copies"] += 1
                db.users[user_id]["active_loans"] -= 1

                return loan

        raise ValueError("No active borrowing record found")
