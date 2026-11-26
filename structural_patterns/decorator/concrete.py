"""Concrete components: base drinks with no toppings yet."""

from component import Beverage


class Espresso(Beverage):
    def description(self) -> str:
        return "Espresso"

    def cost(self) -> float:
        return 1.99


class HouseBlend(Beverage):
    def description(self) -> str:
        return "House Blend Coffee"

    def cost(self) -> float:
        return 0.89
