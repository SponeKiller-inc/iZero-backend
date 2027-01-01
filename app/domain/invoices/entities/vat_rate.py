from decimal import Decimal
from typing import Self

from app.domain.invoices.exceptions.invoice import InvoiceValidationError
from app.domain.shared.services.decimals import validate_decimal


class VatRate:
    """
    Represents a VAT rate from the read-only VAT rate catalogue.

    Attributes:
        id: The VAT rate ID.
        rate: The rate in percent, e.g. 21.00.
    """

    def __init__(self, id: int | None, rate: Decimal):
        self.id = id
        self.rate = rate

    @classmethod
    def create(cls, rate: Decimal) -> Self:
        """
        Creates a new VAT rate.

        Args:
            rate: The rate in percent.

        Returns:
            The newly created VAT rate.

        Raises:
            InvoiceValidationError: If the rate is negative, has more than two
                decimal places or more than 4 digits.
        """
        cls._validate(rate)

        return cls(id=None, rate=rate)

    @staticmethod
    def _validate(rate: Decimal) -> None:
        """
        Validates the fields given to `create`.

        Raises:
            InvoiceValidationError: If the rate is negative, has more than two
                decimal places or more than 4 digits.
        """
        validate_decimal(
            "VAT rate",
            rate,
            InvoiceValidationError,
            max_length=4,
            min_value=Decimal(0),
        )
