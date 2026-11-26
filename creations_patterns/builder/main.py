"""
Builder pattern example.

Flow:
  1. Pick a concrete builder (how parts look).
  2. Give it to the Director (what steps / order).
  3. Call a recipe → get a finished Computer.
"""

from builders import GamingComputerBuilder, OfficeComputerBuilder
from director import Director


def main() -> None:
    director = Director()

    print("=== Full gaming PC ===")
    director.builder = GamingComputerBuilder()
    gaming = director.build_full()
    print(gaming.summary())
    print()

    print("=== Full office PC ===")
    director.builder = OfficeComputerBuilder()
    office = director.build_full()
    print(office.summary())
    print()

    print("=== Minimal office PC (same builder, shorter recipe) ===")
    minimal = director.build_minimal()
    print(minimal.summary())
    print()

    # Client can also drive steps manually (no Director) when needed:
    print("=== Custom build (client calls steps directly) ===")
    custom = GamingComputerBuilder()
    custom.build_cpu()
    custom.build_ram()
    custom.build_storage()
    # skipped GPU and extras on purpose
    print(custom.get_result().summary())


if __name__ == "__main__":
    main()
