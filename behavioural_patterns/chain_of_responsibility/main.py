"""
Chain of Responsibility pattern example.

Purpose: pass a request along a chain of handlers.
Each handler either:
  - processes it, OR
  - forwards it to the next handler

Client sends the request to the FIRST handler only —
it does not know which handler will finally resolve it.

  JuniorSupport → SeniorSupport → Manager
"""

from handlers import JuniorSupport, Manager, SeniorSupport
from request import SupportTicket


def build_support_chain() -> JuniorSupport:
    junior = JuniorSupport()
    senior = SeniorSupport()
    manager = Manager()

    # Build the chain: junior → senior → manager
    junior.set_next(senior).set_next(manager)
    return junior


def main() -> None:
    support = build_support_chain()

    tickets = [
        SupportTicket("Reset password", level=1),
        SupportTicket("Database connection timeout", level=2),
        SupportTicket("Production outage", level=3),
        SupportTicket("Unknown alien bug", level=4),  # nobody handles this
    ]

    print("=== Sending tickets into the chain ===")
    for ticket in tickets:
        print(f"Ticket (level {ticket.level}): {ticket.description}")
        print(f"  → {support.handle(ticket)}")
        print()

    print("=== Key idea ===")
    print("Sender does not pick the handler.")
    print("Each link decides: handle it, or pass it along.")


if __name__ == "__main__":
    main()
