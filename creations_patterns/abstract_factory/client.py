"""Client code that works with factories and products only through abstracts.

The client never imports concrete product classes. Switching platform means
passing a different concrete factory — product families stay consistent.
"""

from factories import GUIFactory


class Application:
    def __init__(self, factory: GUIFactory) -> None:
        self._button = factory.create_button()
        self._checkbox = factory.create_checkbox()

    def paint(self) -> None:
        print(self._button.render())
        print(self._checkbox.render())

    def interact(self) -> None:
        print(self._button.on_click())
        print(self._checkbox.toggle())
