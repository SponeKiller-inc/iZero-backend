from typing import Self

from app.domain.invoices.value_objects.currency_code import CurrencyCode


class Currency:
    """
    Represents a currency from the read-only currency catalogue.

    Attributes:
        id: The currency ID.
        code: The ISO 4217 currency code.
    """

    def __init__(self, id: int | None, code: CurrencyCode):
        self.id = id
        self.code = code

    @classmethod
    def create(cls, code: CurrencyCode) -> Self:
        """
        Creates a new currency.

        Args:
            code: The ISO 4217 currency code.

        Returns:
            The newly created currency.
        """
        return cls(id=None, code=code)
