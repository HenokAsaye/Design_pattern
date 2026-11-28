"""Invoker: triggers commands without knowing the receivers.

The remote only stores Command objects and calls execute() / undo().
It never imports Light or Fan.
"""

from command import Command
from commands import NoCommand


class RemoteControl:
    def __init__(self, slots: int = 3) -> None:
        empty = NoCommand()
        self._on_commands: list[Command] = [empty] * slots
        self._off_commands: list[Command] = [empty] * slots
        self._last: Command = empty

    def set_command(self, slot: int, on_cmd: Command, off_cmd: Command) -> None:
        self._on_commands[slot] = on_cmd
        self._off_commands[slot] = off_cmd

    def press_on(self, slot: int) -> str:
        result = self._on_commands[slot].execute()
        self._last = self._on_commands[slot]
        return result

    def press_off(self, slot: int) -> str:
        result = self._off_commands[slot].execute()
        self._last = self._off_commands[slot]
        return result

    def press_undo(self) -> str:
        return self._last.undo()
