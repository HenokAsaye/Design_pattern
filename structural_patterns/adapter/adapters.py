"""Adapters: translate Target calls into Adaptee calls.

Client → pay(amount)  →  Adapter converts  →  Adaptee's real method
"""

from adaptees import PayPalService, StripeService
from target import PaymentProcessor


class PayPalAdapter(PaymentProcessor):
    """Makes PayPalService look like PaymentProcessor."""

    def __init__(self, paypal: PayPalService) -> None:
        self._paypal = paypal  # composition: wrap the adaptee

    def pay(self, amount: float) -> str:
        cents = int(round(amount * 100))  # dollars → cents
        return self._paypal.send_payment(cents)


class StripeAdapter(PaymentProcessor):
    """Makes StripeService look like PaymentProcessor."""

    def __init__(self, stripe: StripeService) -> None:
        self._stripe = stripe

    def pay(self, amount: float) -> str:
        result = self._stripe.charge(amount, currency="USD")
        return (
            f"{result['provider']}: paid {result['amount']} "
            f"{result['currency']} ({result['status']})"
        )
