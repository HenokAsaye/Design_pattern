"""Abstract factory and concrete factories for UI product families."""

from abc import ABC, abstractmethod

from products import Button, Checkbox, MacButton, MacCheckbox, WindowsButton, WindowsCheckbox


class GUIFactory(ABC):
    """Abstract Factory: creates a family of related UI widgets."""

    @abstractmethod
    def create_button(self) -> Button:
        """Create a button that matches this platform family."""

    @abstractmethod
    def create_checkbox(self) -> Checkbox:
        """Create a checkbox that matches this platform family."""


class WindowsFactory(GUIFactory):
    """Concrete factory for the Windows widget family."""

    def create_button(self) -> Button:
        return WindowsButton()

    def create_checkbox(self) -> Checkbox:
        return WindowsCheckbox()


class MacFactory(GUIFactory):
    """Concrete factory for the macOS widget family."""

    def create_button(self) -> Button:
        return MacButton()

    def create_checkbox(self) -> Checkbox:
        return MacCheckbox()
