"""Component: the common interface for drinks and wrappers."""

from abc import ABC, abstractmethod


class Beverage(ABC):
    @abstractmethod
    def description(self) -> str:
        """Human-readable drink description."""

    @abstractmethod
    def cost(self) -> float:
        """Price in dollars."""
