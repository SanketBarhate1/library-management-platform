class Book:
    @staticmethod
    def create(book_id, title, author, isbn, total_copies=1):
        if not book_id or not title or not author or not isbn:
            raise ValueError("All book fields are mandatory")

        if total_copies < 1:
            raise ValueError("Total copies must be at least 1")

        return {
            "book_id": book_id,
            "title": title,
            "author": author,
            "isbn": isbn,
            "total_copies": total_copies,
            "available_copies": total_copies
        }
