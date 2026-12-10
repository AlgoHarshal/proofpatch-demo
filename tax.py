"""Sales tax with half-up rounding and integer arithmetic."""

RATES = {"OR": 0, "CA": 725, "NY": 400}


def sales_tax(cents: int, state: str) -> int:
    """Round basis-point tax to the nearest whole cent."""
    if cents < 0 or state not in RATES:
        raise ValueError("invalid taxable amount or state")
    return (cents * RATES[state] + 5000) // 10000
