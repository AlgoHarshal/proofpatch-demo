"""Inventory reservations for a single order."""


def reserve(stock: dict[str, int], quantities: dict[str, int]) -> dict[str, int]:
    """Return stock after reservation, rejecting incomplete orders."""
    if any(qty <= 0 or qty > stock.get(sku, 0) for sku, qty in quantities.items()):
        raise ValueError("order cannot be fulfilled")
    return {sku: qty - quantities.get(sku, 0) for sku, qty in stock.items()}
