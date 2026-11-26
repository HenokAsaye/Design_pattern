"""
Adapter pattern example.

Purpose: make an existing class (Adaptee) usable through the interface
your code already expects (Target), without changing the Adaptee.

Think: power plug adapter — wall socket stays the same, device stays
the same; the adapter sits in between and translates.
"""

from adapters import PayPalAdapter, StripeAdapter
from adaptees import PayPalService, StripeService
from target import PaymentProcessor


def checkout(processor: PaymentProcessor, amount: float) -> None:
    """Client: only knows PaymentProcessor.pay — never PayPal/Stripe APIs."""
    print(processor.pay(amount))


def main() -> None:
    print("=== Checkout with PayPal (via adapter) ===")
    paypal = PayPalAdapter(PayPalService())
    checkout(paypal, 19.99)

    print("=== Checkout with Stripe (via adapter) ===")
    stripe = StripeAdapter(StripeService())
    checkout(stripe, 19.99)

    print()
    print("=== Key idea ===")
    print("checkout() never calls send_payment() or charge().")
    print("Adapters translate pay(dollars) into each service's real API.")


if __name__ == "__main__":
    main()
