"""Composite: a node that holds children (leaves and/or other composites)."""

from component import FileSystemItem


class Folder(FileSystemItem):
    def __init__(self, name: str) -> None:
        super().__init__(name)
        self._children: list[FileSystemItem] = []

    def add(self, item: FileSystemItem) -> None:
        self._children.append(item)

    def remove(self, item: FileSystemItem) -> None:
        self._children.remove(item)

    def size(self) -> int:
        # Same operation as File.size(), but summed over the tree
        return sum(child.size() for child in self._children)

    def display(self, indent: int = 0) -> str:
        pad = "  " * indent
        lines = [f"{pad}+ {self.name}/ ({self.size()} B)"]
        for child in self._children:
            lines.append(child.display(indent + 1))
        return "\n".join(lines)
