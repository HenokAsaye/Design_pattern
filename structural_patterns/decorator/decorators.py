"""Decorators: wrap a Beverage and add behavior, still look like a Beverage."""

from component import Beverage


class CondimentDecorator(Beverage):
    """Abstract decorator — holds the wrapped beverage (the 'has-a' link)."""

    def __init__(self, beverage: Beverage) -> None:
        self._beverage = beverage


class Milk(CondimentDecorator):
    def description(self) -> str:
        return f"{self._beverage.description()}, Milk"

    def cost(self) -> float:
        return self._beverage.cost() + 0.30


class Sugar(CondimentDecorator):
    def description(self) -> str:
        return f"{self._beverage.description()}, Sugar"

    def cost(self) -> float:
        return self._beverage.cost() + 0.10


class Whip(CondimentDecorator):
    def description(self) -> str:
        return f"{self._beverage.description()}, Whip"

    def cost(self) -> float:
        return self._beverage.cost() + 0.40
