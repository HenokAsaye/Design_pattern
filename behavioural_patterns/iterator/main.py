"""
Iterator pattern example.

Definition:
  Provide a way to access elements of a collection sequentially
  without exposing its underlying representation.

Roles:
  Iterator           → Iterator (has_next / next)
  Concrete Iterator  → BookShelfIterator
  Aggregate          → Aggregate (create_iterator)
  Concrete Aggregate → BookShelf
  Client             → main() — walks books via the iterator only

Why it matters:
  Client does not depend on list / dict / tree internals.
  You can change how BookShelf stores data; iteration API stays the same.
"""

from bookshelf import Book, BookShelf


def print_shelf(shelf: BookShelf) -> None:
    """Client: only uses create_iterator / has_next / next — never _books."""
    iterator = shelf.create_iterator()
    while iterator.has_next():
        book = iterator.next()
        print(f"  → {book}")


def main() -> None:
    shelf = BookShelf()
    shelf.add(Book("Clean Code", "Robert C. Martin"))
    shelf.add(Book("Design Patterns", "GoF"))
    shelf.add(Book("The Pragmatic Programmer", "Hunt & Thomas"))

    print(f"=== Bookshelf has {shelf.count()} books ===")
    print("Traverse with Iterator:")
    print_shelf(shelf)
    print()

    print("=== Second pass (new iterator, starts from beginning) ===")
    print_shelf(shelf)
    print()

    print("=== Key idea ===")
    print("Collection creates an iterator; client walks with has_next/next.")
    print("Internal storage (_books) stays hidden.")


if __name__ == "__main__":
    main()
