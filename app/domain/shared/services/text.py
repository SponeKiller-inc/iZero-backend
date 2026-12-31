def validate_text(
    name: str,
    value: str | None,
    error: type[Exception],
    max_length: int | None = None,
    required: bool = True,
) -> None:
    """
    Validates a text field.

    Args:
        name: The name of the field, used in the error message.
        value: The value to validate.
        error: The exception raised when the value is invalid.
        max_length: The maximum number of characters, None for no limit.
        required: Whether the value must be given.

    Raises:
        error: If a required value is missing, the value is empty/blank or
            longer than `max_length` characters.
    """
    if value is None and not required:
        return

    if not value or not value.strip():
        raise error(f"{name} must be a non-empty string.")

    if max_length is not None and len(value) > max_length:
        raise error(f"{name} must have at most {max_length} characters.")
