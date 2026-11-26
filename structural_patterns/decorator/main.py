"""
Decorator pattern example.

Purpose: add responsibilities to an object dynamically by wrapping it,
without changing its class or using a huge subclass tree.

  Espresso
    └─ wrapped by Milk
         └─ wrapped by Sugar
              └─ wrapped by Whip

Client still calls description() / cost() on the outermost wrapper.
"""

from component import Beverage
from concrete import Espresso, HouseBlend
from decorators import Milk, Sugar, Whip


def print_order(label: str, drink: Beverage) -> None:
    print(f"{label}: {drink.description()} — ${drink.cost():.2f}")


def main() -> None:
    print("=== Plain drinks ===")
    print_order("1", Espresso())
    print_order("2", HouseBlend())
    print()

    print("=== Decorated step by step ===")
    drink: Beverage = Espresso()
    print_order("base", drink)

    drink = Milk(drink)
    print_order("+ milk", drink)

    drink = Sugar(drink)
    print_order("+ sugar", drink)

    drink = Whip(drink)
    print_order("+ whip", drink)
    print()

    print("=== Another combo (House Blend + Milk + Milk + Sugar) ===")
    double_milk = Sugar(Milk(Milk(HouseBlend())))
    print_order("order", double_milk)
    print()

    print("=== Key idea ===")
    print("Decorators implement Beverage and wrap another Beverage.")
    print("Stack as many as you want — no EspressoWithMilkAndSugar class.")


if __name__ == "__main__":
    main()
