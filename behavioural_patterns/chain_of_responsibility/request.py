"""The request that travels along the chain."""

from dataclasses import dataclass


@dataclass
class SupportTicket:
    """A customer issue with a difficulty level 1–3."""

    description: str
    level: int  # 1 = easy, 2 = medium, 3 = hard
