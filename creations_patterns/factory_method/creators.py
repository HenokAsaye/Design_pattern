"""Creator hierarchy: shared business logic + factory method hook.

The Creator does NOT know the concrete Transport class.
Subclasses override create_transport() to pick Truck / Ship / Airplane.
"""

from abc import ABC, abstractmethod

from products import Airplane, Ship, Transport, Truck


class Logistics(ABC):
    """Abstract Creator.

    plan_delivery() is the shared workflow.
    create_transport() is the Factory Method subclasses customize.
    """

    @abstractmethod
    def create_transport(self) -> Transport:
        """Factory Method: subclasses decide which Transport to invent."""

    def plan_delivery(self, cargo: str) -> str:
        """Business logic that only depends on the Transport interface."""
        transport = self.create_transport()  # <-- factory method call
        steps = [
            f"Planning delivery of '{cargo}'",
            f"Using: {type(transport).__name__}",
            transport.deliver(cargo),
            "Delivery complete",
        ]
        return "\n".join(steps)


class RoadLogistics(Logistics):
    """Concrete Creator → Truck."""

    def create_transport(self) -> Transport:
        return Truck()


class SeaLogistics(Logistics):
    """Concrete Creator → Ship."""

    def create_transport(self) -> Transport:
        return Ship()


class AirLogistics(Logistics):
    """Concrete Creator → Airplane."""

    def create_transport(self) -> Transport:
        return Airplane()
