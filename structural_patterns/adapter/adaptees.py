"""Adaptees: existing / third-party classes with incompatible APIs.

We do NOT change these. The Adapter wraps them instead.
"""


class PayPalService:
    """Legacy SDK: expects cents (int), different method name."""

    def send_payment(self, amount_cents: int) -> str:
        return f"PayPal: paid {amount_cents} cents"


class StripeService:
    """Modern SDK: dollars + currency, different method name."""

    def charge(self, amount_dollars: float, currency: str) -> dict:
        return {
            "status": "ok",
            "provider": "Stripe",
            "amount": amount_dollars,
            "currency": currency,
        }
