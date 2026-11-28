"""Forest holds many Tree contexts; types stay shared via the factory."""

from factory import TreeFactory
from flyweight import Tree


class Forest:
    def __init__(self) -> None:
        self._trees: list[Tree] = []

    def plant_tree(self, x: int, y: int, name: str, color: str, texture: str) -> None:
        tree_type = TreeFactory.get_tree_type(name, color, texture)
        self._trees.append(Tree(x, y, tree_type))

    def draw(self) -> list[str]:
        return [tree.draw() for tree in self._trees]

    def tree_count(self) -> int:
        return len(self._trees)
