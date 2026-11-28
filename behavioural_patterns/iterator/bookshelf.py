"""Concrete aggregate + concrete iterator.

The bookshelf HIDES its internal list.
Clients traverse books only through an Iterator — they never touch _books.
"""

from aggregate import Aggregate
from iterator import Iterator


class Book:
    def __init__(self, title: str, author: str) -> None:
        self.title = title
        self.author = author

    def __str__(self) -> str:
        return f"'{self.title}' by {self.author}"


class BookShelfIterator(Iterator):
    """Concrete iterator: remembers the current position in the shelf."""

    def __init__(self, books: list[Book]) -> None:
        self._books = books
        self._index = 0

    def has_next(self) -> bool:
        return self._index < len(self._books)

    def next(self) -> Book:
        if not self.has_next():
            raise StopIteration("No more books")
        book = self._books[self._index]
        self._index += 1
        return book


class BookShelf(Aggregate):
    """Concrete aggregate: stores books privately."""

    def __init__(self) -> None:
        self._books: list[Book] = []  # private — client should not use this

    def add(self, book: Book) -> None:
        self._books.append(book)

    def count(self) -> int:
        return len(self._books)

    def create_iterator(self) -> Iterator:
        # Hand out a walker — not the raw list
        return BookShelfIterator(self._books)
