"""Concrete commands: bind a Receiver action into a Command object."""

from command import Command
from receiver import Fan, Light


class LightOnCommand(Command):
    def __init__(self, light: Light) -> None:
        self._light = light

    def execute(self) -> str:
        return self._light.on()

    def undo(self) -> str:
        return self._light.off()


class LightOffCommand(Command):
    def __init__(self, light: Light) -> None:
        self._light = light

    def execute(self) -> str:
        return self._light.off()

    def undo(self) -> str:
        return self._light.on()


class FanSpeedCommand(Command):
    """Stores previous speed so undo can restore it."""

    def __init__(self, fan: Fan, speed: int) -> None:
        self._fan = fan
        self._speed = speed
        self._prev_speed = 0

    def execute(self) -> str:
        self._prev_speed = self._fan.speed
        return self._fan.set_speed(self._speed)

    def undo(self) -> str:
        return self._fan.set_speed(self._prev_speed)


class NoCommand(Command):
    """Null Object: empty slot on the remote (safe default)."""

    def execute(self) -> str:
        return "(no command assigned)"

    def undo(self) -> str:
        return "(no command to undo)"
