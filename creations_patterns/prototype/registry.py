"""Prototype Registry: store named prototypes and clone them by key.

Client asks for a name → gets a fresh clone, never the shared original.
"""

from prototypes import Shape


class PrototypeRegistry:
    def __init__(self) -> None:
        self._items: dict[str, Shape] = {}

    def register(self, name: str, prototype: Shape) -> None:
        self._items[name] = prototype

    def unregister(self, name: str) -> None:
        self._items.pop(name, None)

    def clone(self, name: str) -> Shape:
        try:
            return self._items[name].clone()
        except KeyError as exc:
            raise KeyError(f"No prototype registered as {name!r}") from exc

    def available(self) -> list[str]:
        return sorted(self._items)
