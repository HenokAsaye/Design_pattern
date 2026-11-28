"""Flyweight = shared intrinsic state.

Intrinsic (shared):  species, color, texture  → stored ONCE per tree type
Extrinsic (unique):  x, y position           → passed in when drawing
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class TreeType:
    """Flyweight: immutable shared data for many trees of the same kind."""

    name: str
    color: str
    texture: str

    def draw(self, x: int, y: int) -> str:
        # Extrinsic state (x, y) comes from outside — not stored here
        return (
            f"Draw {self.name} ({self.color}, {self.texture}) "
            f"at ({x}, {y})"
        )


@dataclass
class Tree:
    """Context: one tree in the forest (unique position + shared type)."""

    x: int
    y: int
    tree_type: TreeType  # reference to the shared flyweight

    def draw(self) -> str:
        return self.tree_type.draw(self.x, self.y)
