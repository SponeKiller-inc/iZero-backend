from decimal import ROUND_HALF_UP, Decimal


def round_amount(value: Decimal, decimal_places: int = 2) -> Decimal:
    """
    Rounds an amount to `decimal_places` decimal places, halves away from
    zero.

    Args:
        value: The amount to round.
        decimal_places: The number of decimal places to round to.

    Returns:
        The amount rounded to `decimal_places` decimal places.
    """
    return value.quantize(
        Decimal(1).scaleb(-decimal_places), rounding=ROUND_HALF_UP
    )
