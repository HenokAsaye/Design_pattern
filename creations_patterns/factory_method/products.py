"""Product hierarchy: one product interface, many concrete products."""

from abc import ABC, abstractmethod


class Transport(ABC):
    """Abstract Product."""

    @abstractmethod
    def deliver(self, cargo: str) -> str:
        """Deliver cargo and describe how."""


class Truck(Transport):
    """Concrete Product — road delivery."""

    def deliver(self, cargo: str) -> str:
        return f"Delivering '{cargo}' by truck on the highway"


class Ship(Transport):
    """Concrete Product — sea delivery."""

    def deliver(self, cargo: str) -> str:
        return f"Delivering '{cargo}' by ship across the ocean"


class Airplane(Transport):
    """Concrete Product — air delivery."""

    def deliver(self, cargo: str) -> str:
        return f"Delivering '{cargo}' by airplane through the sky"
