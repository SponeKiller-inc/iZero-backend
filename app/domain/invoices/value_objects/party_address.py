from dataclasses import dataclass


@dataclass(frozen=True)
class PartyAddress:
    """
    Address of an invoice party as it is written on the invoice; taken from
    the party's validated address.

    Attributes:
        street: The street with the building number.
        city: The city.
        postal_code: The postal code.
        country: The country name.
    """
    street: str
    city: str
    postal_code: str
    country: str
