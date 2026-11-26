"""
Prototype pattern example.

Purpose: create new objects by cloning existing ones (prototypes),
then tweak the copy. Avoids repeating expensive / verbose setup.
"""

from prototypes import Circle, Document, Rectangle, Style
from registry import PrototypeRegistry


def main() -> None:
    # --- 1. Seed prototypes (created once, configured carefully) ---
    red_circle = Circle(0, 0, Style("red", 2), radius=10)
    blue_rect = Rectangle(0, 0, Style("blue", 1), width=40, height=20)

    registry = PrototypeRegistry()
    registry.register("red_circle", red_circle)
    registry.register("blue_rect", blue_rect)

    print("Registered prototypes:", registry.available())
    print()

    # --- 2. Clone from registry, then customize the copy ---
    print("=== Clone & customize ===")
    c1 = registry.clone("red_circle")
    c1.x, c1.y = 100, 50
    c1.style.color = "crimson"  # safe: deep-copied style

    c2 = registry.clone("red_circle")
    c2.x, c2.y = 200, 50
    c2.radius = 15

    r1 = registry.clone("blue_rect")
    r1.x, r1.y = 10, 10
    r1.width = 80

    print("original:", red_circle.draw())
    print("clone c1:", c1.draw())
    print("clone c2:", c2.draw())
    print("clone r1:", r1.draw())
    print()

    # Prove original was not mutated by c1's color change
    print("=== Independence check ===")
    print("original color still:", red_circle.style.color)
    print("c1 color:", c1.style.color)
    print()

    # --- 3. Clone a whole document (composite of prototypes) ---
    print("=== Document clone ===")
    template = Document("Slide template", shapes=[red_circle, blue_rect])
    slide = template.clone()
    slide.title = "Q1 Report"
    slide.shapes[0].x = 30
    slide.shapes[0].style.color = "green"

    print(template.describe())
    print()
    print(slide.describe())


if __name__ == "__main__":
    main()
