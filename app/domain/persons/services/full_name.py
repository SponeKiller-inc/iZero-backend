def full_name(
    first_name: str,
    last_name: str,
    prefix_titles: list[str],
    suffix_titles: list[str],
) -> str:
    """
    Writes the name of a natural person with the titles, e.g.
    "Ing. Jan Novák, Ph.D."

    Args:
        first_name: The first name.
        last_name: The last name.
        prefix_titles: Titles written before the name, in their order.
        suffix_titles: Titles written after the name, in their order.

    Returns:
        The full name.
    """
    name = " ".join([*prefix_titles, first_name, last_name])

    return ", ".join([name, *suffix_titles])
