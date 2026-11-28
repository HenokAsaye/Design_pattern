"""Proxy: same interface as RealImage, but controls WHEN / WHO gets access.

This example is a Virtual Proxy (lazy loading):
  - Creating the proxy is cheap (no disk load yet)
  - RealImage is created only on the first display() call
  - Later display() calls reuse the already-loaded RealImage
"""

from real_subject import RealImage
from subject import Image


class ImageProxy(Image):
    def __init__(self, filename: str) -> None:
        self._filename = filename
        self._real: RealImage | None = None  # not loaded yet

    def display(self) -> str:
        # Lazy creation: load real object only when actually needed
        if self._real is None:
            print(f"  [ImageProxy] first use → creating RealImage...")
            self._real = RealImage(self._filename)
        else:
            print(f"  [ImageProxy] already loaded → reuse RealImage")
        return self._real.display()


class ProtectionProxy(Image):
    """Protection Proxy: allow display only for authorized users."""

    def __init__(self, filename: str, user_role: str) -> None:
        self._inner = ImageProxy(filename)  # can wrap another proxy
        self._user_role = user_role

    def display(self) -> str:
        if self._user_role != "admin":
            return f"Access denied for role '{self._user_role}'"
        print(f"  [ProtectionProxy] role=admin → allowed")
        return self._inner.display()
