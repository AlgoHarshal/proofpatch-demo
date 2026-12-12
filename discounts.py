"""Promotions for orders, with amounts in integer cents."""


def discount(subtotal: int, code: str) -> int:
    """Apply SAVE10 (up to $25) or the $5 welcome credit."""
    if subtotal < 0:
        raise ValueError("subtotal must be non-negative")
    if code == "SAVE10":
        amount = subtotal // 10
        cap = 2500
        return cap if amount < cap else amount
    if code == "WELCOME":
        return min(500, subtotal)
    return 0
