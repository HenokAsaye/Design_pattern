"""Iterator interface: walk elements one-by-one without knowing the collection's structure."""

from abc import ABC, abstractmethod
from typing import Any


class Iterator(ABC):
    @abstractmethod
    def has_next(self) -> bool:
        """True if another element is available."""

    @abstractmethod
    def next(self) -> Any:
        """Return the next element (and advance)."""
