"""Receiver: the object that knows how to perform the real work.

Commands call methods on the receiver — they do not contain the
business logic themselves.
"""


class Light:
    def __init__(self, location: str) -> None:
        self.location = location
        self._on = False

    def on(self) -> str:
        self._on = True
        return f"{self.location} light is ON"

    def off(self) -> str:
        self._on = False
        return f"{self.location} light is OFF"

    def status(self) -> str:
        state = "ON" if self._on else "OFF"
        return f"{self.location} light: {state}"


class Fan:
    def __init__(self, location: str) -> None:
        self.location = location
        self._speed = 0  # 0 = off, 1..3 = speeds

    @property
    def speed(self) -> int:
        return self._speed

    def set_speed(self, speed: int) -> str:
        self._speed = max(0, min(3, speed))
        if self._speed == 0:
            return f"{self.location} fan is OFF"
        return f"{self.location} fan speed set to {self._speed}"

    def status(self) -> str:
        if self._speed == 0:
            return f"{self.location} fan: OFF"
        return f"{self.location} fan: speed {self._speed}"
