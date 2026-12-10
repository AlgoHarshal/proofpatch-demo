"""Cover shop behavior and boundary cases."""

import pytest

from cart import total
from discounts import discount
from inventory import reserve
from tax import sales_tax


@pytest.mark.parametrize("subtotal,code,expected", [
    (9900, "SAVE10", 990), (25000, "SAVE10", 2500), (45000, "SAVE10", 2500),
    (120, "WELCOME", 120), (1000, "WELCOME", 500), (500, "invalid", 0),
])
def test_discount(subtotal, code, expected):
    assert discount(subtotal, code) == expected


@pytest.mark.parametrize("amount,state,expected", [
    (10000, "CA", 725), (10000, "OR", 0), (12, "NY", 0), (13, "NY", 1),
])
def test_tax(amount, state, expected):
    assert sales_tax(amount, state) == expected


@pytest.mark.parametrize("quantities", [{"tea": 0}, {"mug": 1}, {"tea": 3}])
def test_rejects_unavailable_stock(quantities):
    stock = {"tea": 2}
    with pytest.raises(ValueError):
        reserve(stock, quantities)
    assert stock == {"tea": 2}


def test_reserve_exact_stock():
    assert reserve({"tea": 2, "mug": 1}, {"tea": 2}) == {"tea": 0, "mug": 1}


def test_cart_taxes_discounted_total():
    assert total({"mug": 1500}, {"mug": 2}, "CA", "WELCOME") == 2681


def test_empty_cart():
    assert total({}, {}, "OR") == 0


def test_rejects_negative_quantity():
    with pytest.raises(ValueError):
        total({"tea": 100}, {"tea": -1}, "OR")
