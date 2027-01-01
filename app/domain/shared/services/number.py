def validate_number(
    name: str,
    value: int,
    error: type[Exception],
    max_length: int | None = None,
    min_value: int | None = None,
    max_value: int | None = None,
) -> None:
    """
    Validates a whole number.

    Args:
        name: The name of the field, used in the error message.
        value: The value to validate.
        error: The exception raised when the value is invalid.
        max_length: The maximum number of digits, None for no limit.
        min_value: The lowest allowed value, None for no limit.
        max_value: The highest allowed value, None for no limit.

    Raises:
        error: If the value has more than `max_length` digits or lies
            outside `min_value` and `max_value`.
    """
    if max_length is not None and len(str(abs(value))) > max_length:
        raise error(f"{name} must have at most {max_length} digits.")

    if min_value is not None and value < min_value:
        raise error(f"{name} must be at least {min_value}.")

    if max_value is not None and value > max_value:
        raise error(f"{name} must be at most {max_value}.")
