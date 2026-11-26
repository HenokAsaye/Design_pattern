"""Target: the interface your app already understands and wants to use."""

from abc import ABC, abstractmethod


class PaymentProcessor(ABC):
    """What the client code expects."""

    @abstractmethod
    def pay(self, amount: float) -> str:
        """Charge `amount` in dollars. Return a confirmation message."""
