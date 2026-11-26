"""Component: common interface for leaves and composites."""

from abc import ABC, abstractmethod


class FileSystemItem(ABC):
    """Treat files and folders the same way from the outside."""

    def __init__(self, name: str) -> None:
        self.name = name

    @abstractmethod
    def size(self) -> int:
        """Size in bytes (file size, or sum of children for a folder)."""

    @abstractmethod
    def display(self, indent: int = 0) -> str:
        """Pretty-print this item (and children, if any)."""
