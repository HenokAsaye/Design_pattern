"""Subject: the interface BOTH the real object and the proxy implement.

Client only knows this interface — it does not care if it talks to
RealImage or ImageProxy.
"""

from abc import ABC, abstractmethod


class Image(ABC):
    @abstractmethod
    def display(self) -> str:
        """Show the image (may be expensive for the real object)."""
