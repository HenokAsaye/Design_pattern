"""
Proxy pattern example.

Purpose: provide a stand-in (proxy) for another object to control
access — when it is created, how it is used, or who may use it.

Client → Image (interface) → Proxy → RealImage

Important:
  Proxy and RealImage share the SAME interface (Image).
  Client code does not change if you swap RealImage for ImageProxy.
"""

from proxy import ImageProxy, ProtectionProxy
from subject import Image


def show(label: str, image: Image) -> None:
    """Client: only depends on Image — never on RealImage directly."""
    print(f"{label}: {image.display()}")


def main() -> None:
    print("=== 1) Virtual Proxy (lazy load) ===")
    print("Create proxy (cheap — file NOT loaded yet):")
    photo: Image = ImageProxy("vacation.png")
    print()

    print("First display() → loads RealImage:")
    show("view #1", photo)
    print()

    print("Second display() → reuses RealImage (no reload):")
    show("view #2", photo)
    print()

    print("=== 2) Protection Proxy (access control) ===")
    guest = ProtectionProxy("secret.png", user_role="guest")
    admin = ProtectionProxy("secret.png", user_role="admin")
    show("guest", guest)
    show("admin", admin)
    print()

    print("=== Key idea ===")
    print("Proxy looks like the real object (same Image interface).")
    print("It adds control: delay creation, reuse, or check permissions.")


if __name__ == "__main__":
    main()
