"""Prototype interface and concrete prototypes.

Cloning copies an existing object instead of rebuilding it with __init__.
Nested mutable state must be deep-copied so clones stay independent.

"""

from __future__ import annotations

from abc import ABC, abstractmethod
from copy import deepcopy
from dataclasses import dataclass, field


@dataclass
class Style:
    """Nested mutable config — cloning must copy this, not share it."""

    color: str
    border_width: int


class Shape(ABC):
    """Abstract Prototype."""

    def __init__(self, x: int, y: int, style: Style) -> None:
        self.x = x
        self.y = y
        self.style = style

    @abstractmethod
    def clone(self) -> Shape:
        """Return an independent copy of this shape."""

    @abstractmethod
    def draw(self) -> str:
        ...


class Circle(Shape):
    def __init__(self, x: int, y: int, style: Style, radius: int) -> None:
        super().__init__(x, y, style)
        self.radius = radius

    def clone(self) -> Circle:
        # Deep-copy style so changing the clone's color won't affect the original.
        return Circle(self.x, self.y, deepcopy(self.style), self.radius)

    def draw(self) -> str:
        return (
            f"Circle(center=({self.x}, {self.y}), r={self.radius}, "
            f"color={self.style.color}, border={self.style.border_width})"
        )


class Rectangle(Shape):
    def __init__(
        self, x: int, y: int, style: Style, width: int, height: int
    ) -> None:
        super().__init__(x, y, style)
        self.width = width
        self.height = height

    def clone(self) -> Rectangle:
        return Rectangle(
            self.x,
            self.y,
            deepcopy(self.style),
            self.width,
            self.height,
        )

    def draw(self) -> str:
        return (
            f"Rectangle(origin=({self.x}, {self.y}), "
            f"{self.width}x{self.height}, color={self.style.color}, "
            f"border={self.style.border_width})"
        )


@dataclass
class Document:
    """Composite example: clone a whole document of shapes."""

    title: str
    shapes: list[Shape] = field(default_factory=list)

    def clone(self) -> Document:
        return Document(
            title=self.title,
            shapes=[shape.clone() for shape in self.shapes],
        )

    def describe(self) -> str:
        body = "\n  ".join(s.draw() for s in self.shapes) or "(empty)"
        return f"Document '{self.title}':\n  {body}"
