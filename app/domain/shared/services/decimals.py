from decimal import Decimal


def validate_decimal(
    name: str,
    value: Decimal,
    error: type[Exception],
    max_length: int,
    decimal_places: int = 2,
    min_value: Decimal | None = None,
    max_value: Decimal | None = None,
) -> None:
    """
    Validates a decimal.

    Args:
        name: The name of the field, used in the error message.
        value: The value to validate.
        error: The exception raised when the value is invalid.
        max_length: The maximum number of digits of the value.
        decimal_places: The maximum number of decimal places of the value.
        min_value: The lowest allowed value, None for no limit.
        max_value: The highest allowed value, None for no limit.

    Raises:
        error: If the value is not finite, has more than `decimal_places`
            decimal places or more than `max_length` digits, or lies outside
            `min_value` and `max_value`.
    """
    if not value.is_finite():
        raise error(f"{name} must be a finite number.")

    # Checked first: quantize fails on numbers beyond the decimal precision
    if abs(value) >= Decimal(10) ** (max_length - decimal_places):
        raise error(f"{name} must have at most {max_length} digits.")

    if value != value.quantize(Decimal(1).scaleb(-decimal_places)):
        raise error(
            f"{name} must have at most {decimal_places} decimal places."
        )

    if min_value is not None and value < min_value:
        raise error(f"{name} must be at least {min_value}.")

    if max_value is not None and value > max_value:
        raise error(f"{name} must be at most {max_value}.")
