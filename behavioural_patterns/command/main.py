"""
Command pattern example.

Definition:
  Encapsulate a request as an object, so you can parameterize clients
  with different requests, queue/log them, and support undo.

Roles in this code:
  Command   → Command interface (execute / undo)
  Receiver  → Light, Fan  (do the real work)
  Concrete  → LightOnCommand, LightOffCommand, FanSpeedCommand
  Invoker   → RemoteControl  (presses buttons, does not know devices)
  Client    → main()  (wires receivers + commands into the invoker)

Flow:
  Client creates receivers and command objects
      → assigns commands to remote slots
          → Invoker.press_on(slot) → command.execute() → receiver action
"""

from commands import FanSpeedCommand, LightOffCommand, LightOnCommand
from invoker import RemoteControl
from receiver import Fan, Light


def main() -> None:
    # --- Receivers (the devices) ---
    living_room = Light("Living room")
    ceiling_fan = Fan("Living room")

    # --- Concrete commands (request objects) ---
    living_on = LightOnCommand(living_room)
    living_off = LightOffCommand(living_room)
    fan_high = FanSpeedCommand(ceiling_fan, speed=3)
    fan_off = FanSpeedCommand(ceiling_fan, speed=0)

    # --- Invoker (remote) — only knows Command, not Light/Fan ---
    remote = RemoteControl(slots=2)
    remote.set_command(0, living_on, living_off)
    remote.set_command(1, fan_high, fan_off)

    print("=== Press buttons (Invoker → Command → Receiver) ===")
    print("slot 0 ON :", remote.press_on(0))
    print("slot 1 ON :", remote.press_on(1))
    print("status    :", living_room.status(), "|", ceiling_fan.status())
    print()

    print("=== Undo last command ===")
    print("UNDO      :", remote.press_undo())
    print("status    :", living_room.status(), "|", ceiling_fan.status())
    print()

    print("=== Turn light off, then undo ===")
    print("slot 0 OFF:", remote.press_off(0))
    print("UNDO      :", remote.press_undo())
    print("status    :", living_room.status())
    print()

    print("=== Key idea ===")
    print("A Command turns a method call into an object.")
    print("Invoker runs commands; Receiver does the real work.")
    print("That decoupling enables undo, queueing, and logging.")


if __name__ == "__main__":
    main()
