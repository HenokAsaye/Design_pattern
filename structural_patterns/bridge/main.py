"""
Bridge pattern example.

Purpose: split a big inheritance tree into two hierarchies that connect
through composition:

  Abstraction (Remote)  ──bridge──►  Implementation (Device)

So you can mix any remote with any device without classes like
TVBasicRemote, TVAdvancedRemote, RadioBasicRemote, RadioAdvancedRemote...
"""

from abstractions import AdvancedRemoteControl, RemoteControl
from implementations import Radio, TV


def demo(remote: RemoteControl, label: str) -> None:
    print(f"=== {label} ===")
    print(remote.toggle_power())
    print(remote.volume_up())
    print(remote.volume_up())
    print(remote.status())
    print()


def main() -> None:
    # Mix freely: basic remote + TV
    demo(RemoteControl(TV()), "Basic remote + TV")

    # Same basic remote API + Radio
    demo(RemoteControl(Radio()), "Basic remote + Radio")

    # Advanced remote + TV (mute / favorite only on this abstraction)
    print("=== Advanced remote + TV ===")
    advanced = AdvancedRemoteControl(TV())
    print(advanced.toggle_power())
    print(advanced.set_favorite_volume())
    print(advanced.mute())
    print(advanced.status())
    print()

    # Advanced remote + Radio — new combo, no new class explosion
    print("=== Advanced remote + Radio ===")
    advanced_radio = AdvancedRemoteControl(Radio())
    print(advanced_radio.toggle_power())
    print(advanced_radio.volume_down())
    print(advanced_radio.status())
    print()

    print("=== Key idea ===")
    print("Remotes (abstraction) and Devices (implementation) change separately.")
    print("The bridge is the device reference inside the remote.")


if __name__ == "__main__":
    main()
