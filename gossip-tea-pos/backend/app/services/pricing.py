"""
Pricing helpers for inclusive tax calculations.
"""

from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP, getcontext
from typing import Tuple

getcontext().prec = 28

TWOPLACES = Decimal("0.01")


def quantize_amount(value: Decimal) -> Decimal:
    return value.quantize(TWOPLACES, rounding=ROUND_HALF_UP)


def calc_tax_inclusive(total_incl: Decimal, tax_pct: Decimal) -> Tuple[Decimal, Decimal]:
    """
    Split an inclusive price into net+tax given a tax percentage.
    """
    if tax_pct == 0:
        net = quantize_amount(total_incl)
        return net, Decimal("0.00")

    divisor = Decimal("1") + (tax_pct / Decimal("100"))
    net = quantize_amount(total_incl / divisor)
    tax = quantize_amount(total_incl - net)
    return net, tax
