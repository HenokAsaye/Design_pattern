"""Handler base: try to handle the request, otherwise pass it to the next link."""

from __future__ import annotations

from abc import ABC, abstractmethod

from request import SupportTicket


class Handler(ABC):
    def __init__(self) -> None:
        self._next: Handler | None = None

    def set_next(self, handler: Handler) -> Handler:
        """Link the next handler and return it (allows chaining calls)."""
        self._next = handler
        return handler

    def handle(self, ticket: SupportTicket) -> str:
        """Template: handle here, or forward to the next handler."""
        if self.can_handle(ticket):
            return self.process(ticket)
        if self._next is not None:
            return self._next.handle(ticket)
        return f"No handler could resolve: '{ticket.description}' (level {ticket.level})"

    @abstractmethod
    def can_handle(self, ticket: SupportTicket) -> bool:
        """True if THIS handler is responsible for the ticket."""

    @abstractmethod
    def process(self, ticket: SupportTicket) -> str:
        """Actually resolve the ticket."""
