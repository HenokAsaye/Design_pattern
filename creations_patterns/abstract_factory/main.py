"""
Abstract Factory example.

Client code depends only on abstract factory and product interfaces.
Switching families (Windows <-> macOS) does not change client logic.
"""

from factories import GUIFactory, MacFactory, WindowsFactory


def render_ui(factory: GUIFactory) -> None:
    """Client: builds a UI from whatever family the factory provides."""
    button = factory.create_button()
    checkbox = factory.create_checkbox()

    print(button.render())
    print(button.on_click())
    print(checkbox.render())
    print(checkbox.toggle())
    print(checkbox.render())
    print()


def get_factory(os_name: str) -> GUIFactory:
    """Pick a concrete factory from a simple configuration value."""
    factories = {
        "windows": WindowsFactory,
        "mac": MacFactory,
    }
    try:
        return factories[os_name.lower()]()
    except KeyError as exc:
        raise ValueError(f"Unsupported OS: {os_name!r}. Use 'windows' or 'mac'.") from exc


if __name__ == "__main__":
    print("=== Windows UI family ===")
    render_ui(get_factory("windows"))

    print("=== macOS UI family ===")
    render_ui(get_factory("mac"))
