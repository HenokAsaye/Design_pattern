"""Aggregate (collection) interface: can create an iterator over itself."""

from abc import ABC, abstractmethod

from iterator import Iterator


class Aggregate(ABC):
    @abstractmethod
    def create_iterator(self) -> Iterator:
        """Return a new iterator for this collection."""
