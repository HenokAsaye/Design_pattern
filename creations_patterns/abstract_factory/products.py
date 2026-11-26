"""Abstract products and concrete product families."""

from abc import ABC, abstractmethod


# --- Abstract Products ---

class Button(ABC):
    @abstractmethod
    def render(self) -> str:
        """Draw the button."""

    @abstractmethod
    def on_click(self) -> str:
        """Handle a click event."""


class Checkbox(ABC):
    @abstractmethod
    def render(self) -> str:
        """Draw the checkbox."""

    @abstractmethod
    def toggle(self) -> str:
        """Toggle checked state."""


# --- Windows Family ---

class WindowsButton(Button):
    def render(self) -> str:
        return "[Windows Button] flat rectangle with system font"

    def on_click(self) -> str:
        return "Windows button clicked"


class WindowsCheckbox(Checkbox):
    def __init__(self) -> None:
        self._checked = False

    def render(self) -> str:
        mark = "x" if self._checked else " "
        return f"[Windows Checkbox] [{mark}]"

    def toggle(self) -> str:
        self._checked = not self._checked
        return f"Windows checkbox is now {'checked' if self._checked else 'unchecked'}"


# --- macOS Family ---

class MacButton(Button):
    def render(self) -> str:
        return "[macOS Button] rounded pill with SF Pro"

    def on_click(self) -> str:
        return "macOS button clicked"


class MacCheckbox(Checkbox):
    def __init__(self) -> None:
        self._checked = False

    def render(self) -> str:
        mark = "✓" if self._checked else " "
        return f"[macOS Checkbox] ({mark})"

    def toggle(self) -> str:
        self._checked = not self._checked
        return f"macOS checkbox is now {'checked' if self._checked else 'unchecked'}"
