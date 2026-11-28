"""Facade: one simple API that orchestrates many subsystems."""

from subsystems import (
    Amplifier,
    PopcornPopper,
    Projector,
    Screen,
    StreamingPlayer,
    TheaterLights,
)


class HomeTheaterFacade:
    """
    Hides the messy startup / shutdown sequence.
    Client calls watch_movie() / end_movie() instead of 10+ subsystem calls.
    """

    def __init__(
        self,
        amp: Amplifier,
        player: StreamingPlayer,
        projector: Projector,
        lights: TheaterLights,
        screen: Screen,
        popper: PopcornPopper,
    ) -> None:
        self._amp = amp
        self._player = player
        self._projector = projector
        self._lights = lights
        self._screen = screen
        self._popper = popper

    def watch_movie(self, movie: str) -> list[str]:
        steps = [
            "Get ready to watch a movie...",
            self._popper.on(),
            self._popper.pop(),
            self._lights.dim(10),
            self._screen.down(),
            self._projector.on(),
            self._projector.wide_screen_mode(),
            self._amp.on(),
            self._amp.set_streaming_player(),
            self._amp.set_volume(5),
            self._player.on(),
            self._player.play(movie),
        ]
        return steps

    def end_movie(self) -> list[str]:
        steps = [
            "Shutting movie theater down...",
            self._popper.off(),
            self._lights.on(),
            self._screen.up(),
            self._projector.off(),
            self._amp.off(),
            self._player.stop(),
            self._player.off(),
        ]
        return steps
