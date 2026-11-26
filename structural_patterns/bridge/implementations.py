"""Implementor hierarchy: the 'how' side of the bridge.

Devices can change independently of remotes (the abstraction side).
"""

from abc import ABC, abstractmethod


class Device(ABC):
    """Implementor: low-level device operations."""

    def __init__(self) -> None:
        self._on = False
        self._volume = 30

    @abstractmethod
    def name(self) -> str:
        ...

    def is_enabled(self) -> bool:
        return self._on

    def enable(self) -> str:
        self._on = True
        return f"{self.name()} powered ON"

    def disable(self) -> str:
        self._on = False
        return f"{self.name()} powered OFF"

    def get_volume(self) -> int:
        return self._volume

    def set_volume(self, percent: int) -> str:
        self._volume = max(0, min(100, percent))
        return f"{self.name()} volume set to {self._volume}%"


class TV(Device):
    """Concrete Implementor."""

    def name(self) -> str:
        return "TV"

    def enable(self) -> str:
        msg = super().enable()
        return f"{msg} (HDMI input ready)"


class Radio(Device):
    """Concrete Implementor."""

    def name(self) -> str:
        return "Radio"

    def enable(self) -> str:
        msg = super().enable()
        return f"{msg} (tuned to FM)"
