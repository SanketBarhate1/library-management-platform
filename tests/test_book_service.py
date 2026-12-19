import pytest
from database.db import db
from app.services.library_service import LibraryService


@pytest.fixture(autouse=True)
def reset_database():
    db.reset()
    yield
    db.reset()


def test_add_book_success():
    book = LibraryService.add_book(
        "B100", "Python Basics", "John", "1234567890", 5
    )
    assert book["book_id"] == "B100"
    assert book["available_copies"] == 5


def test_duplicate_book():
    with pytest.raises(ValueError, match="already exists"):
        LibraryService.add_book(
            "B001", "Duplicate Book", "John", "12345"
        )


def test_search_books():
    books = LibraryService.search_books("Cloud Native")
    assert len(books) == 1
    assert books[0]["book_id"] == "B001"


def test_invalid_book_copies():
    with pytest.raises(ValueError):
        LibraryService.add_book(
            "B200", "Python", "John", "12345", 0
        )
