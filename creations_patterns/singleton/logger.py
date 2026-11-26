"""Classic Singleton via __new__.

Rule: no matter how many times you call Logger(...),
you always get the *same* object in memory.
"""

from __future__ import annotations


class Logger:
    _instance: Logger | None = None

    def __new__(cls) -> Logger:
        # First call: create the one-and-only instance.
        # Later calls: return that same instance.
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self) -> None:
        # __init__ runs on EVERY Logger() call, even when __new__
        # returned the existing instance. Guard so setup happens once.
        if getattr(self, "_initialized", False):
            return
        self.messages: list[str] = []
        self._initialized = True

    def log(self, message: str) -> None:
        self.messages.append(message)

    def dump(self) -> str:
        if not self.messages:
            return "(no messages)"
        return "\n".join(f"[{i}] {m}" for i, m in enumerate(self.messages, 1))
