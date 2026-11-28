"""Flyweight factory: create a TreeType once, reuse it forever after."""

from flyweight import TreeType


class TreeFactory:
    _types: dict[tuple[str, str, str], TreeType] = {}

    @classmethod
    def get_tree_type(cls, name: str, color: str, texture: str) -> TreeType:
        key = (name, color, texture)
        if key not in cls._types:
            cls._types[key] = TreeType(name, color, texture)
            print(f"  [factory] created new TreeType: {name}")
        else:
            print(f"  [factory] reusing TreeType: {name}")
        return cls._types[key]

    @classmethod
    def count(cls) -> int:
        return len(cls._types)
