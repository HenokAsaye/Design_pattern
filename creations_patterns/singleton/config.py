"""Practical Singleton: one shared app configuration.

Any module that does AppConfig() talks to the same settings object.
"""

from __future__ import annotations


class AppConfig:
    _instance: AppConfig | None = None

    def __new__(cls) -> AppConfig:
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self) -> None:
        if getattr(self, "_initialized", False):
            return
        self.database_url = "sqlite:///app.db"
        self.debug = False
        self._initialized = True

    def describe(self) -> str:
        return f"AppConfig(database_url={self.database_url!r}, debug={self.debug})"
