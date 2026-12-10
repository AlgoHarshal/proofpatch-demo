"""Cart totals for a small online shop."""

from discounts import discount
from tax import sales_tax


def total(prices: dict[str, int], items: dict[str, int], state: str, code="") -> int:
    """Price the order and apply sales tax to the discounted subtotal."""
    if any(qty <= 0 or prices[sku] < 0 for sku, qty in items.items()):
        raise ValueError("invalid cart item")
    subtotal = sum(prices[sku] * qty for sku, qty in items.items())
    net = subtotal - discount(subtotal, code)
    return net + sales_tax(net, state)
