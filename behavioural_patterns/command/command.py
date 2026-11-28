"""Command: encapsulate a request as an object.

Definition match:
  - execute()  → perform the request
  - undo()     → reverse it (optional but common)
"""

from abc import ABC, abstractmethod


class Command(ABC):
    @abstractmethod
    def execute(self) -> str:
        """Run the encapsulated request."""

    @abstractmethod
    def undo(self) -> str:
        """Reverse the last execute()."""
