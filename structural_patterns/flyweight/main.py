"""
Flyweight pattern example.

Purpose: save memory when you have MANY similar objects.
Share the heavy common data (intrinsic); keep only unique data per object
(extrinsic).

  1_000_000 trees in a game
  but only ~3 TreeType flyweights (Oak, Pine, Birch)

Without flyweight: each tree stores its own name/color/texture copy.
With flyweight:    trees share TreeType objects; only x,y differ.
"""

from factory import TreeFactory
from forest import Forest


def main() -> None:
    forest = Forest()

    print("=== Planting trees ===")
    # Many oaks → still ONE Oak TreeType
    forest.plant_tree(10, 20, "Oak", "green", "rough bark")
    forest.plant_tree(15, 25, "Oak", "green", "rough bark")
    forest.plant_tree(40, 10, "Oak", "green", "rough bark")

    forest.plant_tree(5, 50, "Pine", "dark green", "needle texture")
    forest.plant_tree(8, 55, "Pine", "dark green", "needle texture")

    forest.plant_tree(70, 30, "Birch", "light green", "white bark")
    print()

    print("=== Drawing (extrinsic x,y + shared type) ===")
    for line in forest.draw():
        print(line)
    print()

    print("=== Memory idea ===")
    print(f"Trees in forest:     {forest.tree_count()}")
    print(f"Shared TreeTypes:    {TreeFactory.count()}")
    print("Same type → same flyweight object (not a new copy each time).")
    print()

    print("=== Key idea ===")
    print("Intrinsic (shared):  name, color, texture")
    print("Extrinsic (unique):  x, y  — passed into draw()")


if __name__ == "__main__":
    main()
