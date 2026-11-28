"""
Facade pattern example.

Purpose: give clients a simple interface to a complex set of subsystems.
The facade does not add new features — it organizes existing ones.

Without facade: client must know amp, player, projector, lights, screen, popper.
With facade:    client only calls watch_movie() / end_movie().
"""

from facade import HomeTheaterFacade
from subsystems import (
    Amplifier,
    PopcornPopper,
    Projector,
    Screen,
    StreamingPlayer,
    TheaterLights,
)


def main() -> None:
    theater = HomeTheaterFacade(
        amp=Amplifier(),
        player=StreamingPlayer(),
        projector=Projector(),
        lights=TheaterLights(),
        screen=Screen(),
        popper=PopcornPopper(),
    )

    print("=== watch_movie('Inception') ===")
    for step in theater.watch_movie("Inception"):
        print(step)
    print()

    print("=== end_movie() ===")
    for step in theater.end_movie():
        print(step)
    print()

    print("=== Key idea ===")
    print("Subsystems stay usable on their own.")
    print("Facade only simplifies the common high-level workflow.")


if __name__ == "__main__":
    main()
