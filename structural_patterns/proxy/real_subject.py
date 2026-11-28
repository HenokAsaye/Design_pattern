"""Real subject: the heavy object we want to control access to."""

from subject import Image


class RealImage(Image):
    def __init__(self, filename: str) -> None:
        self._filename = filename
        self._load_from_disk()  # expensive work happens here

    def _load_from_disk(self) -> None:
        # Pretend this reads a big file from disk / network
        print(f"  [RealImage] loading '{self._filename}' from disk (expensive)...")

    def display(self) -> str:
        return f"Displaying '{self._filename}'"
