"""
Factory Method pattern example.

Purpose: define a creation hook (create_transport) in a base class,
and let subclasses decide WHICH concrete product to instantiate.

Client code calls plan_delivery() — it never writes Truck() / Ship() itself.
"""

from creators import AirLogistics, Logistics, RoadLogistics, SeaLogistics


def run_delivery(logistics: Logistics, cargo: str) -> None:
    """Client depends on Logistics (abstract Creator), not on Truck/Ship."""
    print(logistics.plan_delivery(cargo))
    print()


def main() -> None:
    print("=== Road ===")
    run_delivery(RoadLogistics(), "furniture")

    print("=== Sea ===")
    run_delivery(SeaLogistics(), "cars")

    print("=== Air ===")
    run_delivery(AirLogistics(), "medical supplies")

    # Switching mode = switching Creator subclass.
    # plan_delivery() stays the same; only create_transport() changes.
    print("=== Key idea ===")
    print("Same workflow (plan_delivery).")
    print("Different product (Truck / Ship / Airplane) via factory method.")


if __name__ == "__main__":
    main()
