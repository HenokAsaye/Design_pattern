"""Leaf: a single object with no children."""

from component import FileSystemItem


class File(FileSystemItem):
    def __init__(self, name: str, bytes_size: int) -> None:
        super().__init__(name)
        self._bytes = bytes_size

    def size(self) -> int:
        return self._bytes

    def display(self, indent: int = 0) -> str:
        pad = "  " * indent
        return f"{pad}- {self.name} ({self._bytes} B)"
