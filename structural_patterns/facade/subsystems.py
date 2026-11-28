"""Complex subsystems the client should not have to wire up by hand."""


class Amplifier:
    def on(self) -> str:
        return "Amplifier: on"

    def off(self) -> str:
        return "Amplifier: off"

    def set_volume(self, level: int) -> str:
        return f"Amplifier: volume set to {level}"

    def set_streaming_player(self) -> str:
        return "Amplifier: streaming player input selected"


class StreamingPlayer:
    def on(self) -> str:
        return "StreamingPlayer: on"

    def off(self) -> str:
        return "StreamingPlayer: off"

    def play(self, movie: str) -> str:
        return f"StreamingPlayer: playing '{movie}'"

    def stop(self) -> str:
        return "StreamingPlayer: stopped"


class Projector:
    def on(self) -> str:
        return "Projector: on"

    def off(self) -> str:
        return "Projector: off"

    def wide_screen_mode(self) -> str:
        return "Projector: wide screen mode"


class TheaterLights:
    def dim(self, percent: int) -> str:
        return f"TheaterLights: dimming to {percent}%"

    def on(self) -> str:
        return "TheaterLights: on"


class Screen:
    def down(self) -> str:
        return "Screen: going down"

    def up(self) -> str:
        return "Screen: going up"


class PopcornPopper:
    def on(self) -> str:
        return "PopcornPopper: on"

    def off(self) -> str:
        return "PopcornPopper: off"

    def pop(self) -> str:
        return "PopcornPopper: popping popcorn!"
