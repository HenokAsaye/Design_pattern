"""Abstraction hierarchy: the 'what' side of the bridge.

Each remote holds a Device reference (the bridge link) and delegates
low-level work to it. Remotes and devices vary independently.
"""

from implementations import Device


class RemoteControl:
    """Abstraction: high-level remote UI, talks to Device through the bridge."""

    def __init__(self, device: Device) -> None:
        self._device = device  # <-- the bridge

    def toggle_power(self) -> str:
        if self._device.is_enabled():
            return self._device.disable()
        return self._device.enable()

    def volume_up(self) -> str:
        return self._device.set_volume(self._device.get_volume() + 10)

    def volume_down(self) -> str:
        return self._device.set_volume(self._device.get_volume() - 10)

    def status(self) -> str:
        state = "ON" if self._device.is_enabled() else "OFF"
        return (
            f"Remote → {self._device.name()} | "
            f"power={state} | volume={self._device.get_volume()}%"
        )


class AdvancedRemoteControl(RemoteControl):
    """Refined Abstraction: extra features, same Device bridge."""

    def mute(self) -> str:
        return self._device.set_volume(0)

    def set_favorite_volume(self) -> str:
        return self._device.set_volume(42)
