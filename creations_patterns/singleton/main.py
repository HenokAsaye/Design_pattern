"""
Singleton pattern example.

Purpose: ensure a class has only ONE instance, and provide a
global access point to it. All callers share the same object/state.
"""

from config import AppConfig
from logger import Logger


def service_a() -> None:
    log = Logger()
    log.log("service_a: started")


def service_b() -> None:
    log = Logger()
    log.log("service_b: started")


def load_settings() -> None:
    cfg = AppConfig()
    cfg.debug = True
    cfg.database_url = "postgres://localhost/prod"
    print("load_settings set:", cfg.describe())


def read_settings() -> None:
    # "New" AppConfig() — but it's the same instance load_settings mutated.
    cfg = AppConfig()
    print("read_settings sees:", cfg.describe())


def main() -> None:
    print("=== Same object? (identity) ===")
    a = Logger()
    b = Logger()
    print("a is b:", a is b)
    print("id(a):", id(a))
    print("id(b):", id(b))
    print()

    print("=== Shared state across the app ===")
    service_a()
    service_b()
    # Third "new" Logger still has both messages
    print(Logger().dump())
    print()

    print("=== Shared config ===")
    load_settings()
    read_settings()
    print()

    print("=== Key idea ===")
    print("Logger() and AppConfig() look like constructors,")
    print("but Singleton makes them return the one shared instance.")


if __name__ == "__main__":
    main()
