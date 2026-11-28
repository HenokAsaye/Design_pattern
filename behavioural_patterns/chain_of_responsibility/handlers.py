"""Concrete handlers — each handles one difficulty level, then passes on."""

from handler import Handler
from request import SupportTicket


class JuniorSupport(Handler):
    """Handles easy tickets (level 1)."""

    def can_handle(self, ticket: SupportTicket) -> bool:
        return ticket.level == 1

    def process(self, ticket: SupportTicket) -> str:
        return f"JuniorSupport resolved: '{ticket.description}'"


class SeniorSupport(Handler):
    """Handles medium tickets (level 2)."""

    def can_handle(self, ticket: SupportTicket) -> bool:
        return ticket.level == 2

    def process(self, ticket: SupportTicket) -> str:
        return f"SeniorSupport resolved: '{ticket.description}'"


class Manager(Handler):
    """Handles hard tickets (level 3)."""

    def can_handle(self, ticket: SupportTicket) -> bool:
        return ticket.level == 3

    def process(self, ticket: SupportTicket) -> str:
        return f"Manager resolved: '{ticket.description}'"
