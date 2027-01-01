from decimal import Decimal
from typing import Self

from app.domain.invoices.entities.vat_rate import VatRate
from app.domain.invoices.exceptions.invoice import InvoiceValidationError
from app.domain.invoices.services.amount import round_amount
from app.domain.shared.services.decimals import validate_decimal
from app.domain.shared.services.text import validate_text


class InvoiceLine:
    """
    Represents one billed item of an invoice with its calculated totals.

    Attributes:
        id: The invoice line ID.
        invoice_id: The ID of the invoice the line belongs to.
        description: The description of the billed item.
        quantity: The billed quantity.
        unit: The unit of the quantity, if any.
        unit_price: The price of one unit excluding VAT.
        vat_rate: The VAT rate of the line in percent.
        total_excl_vat: The line total excluding VAT.
        vat_amount: The VAT amount of the line.
        total_incl_vat: The line total including VAT.
    """

    def __init__(
        self,
        id: int | None,
        invoice_id: int,
        description: str,
        quantity: Decimal,
        unit: str | None,
        unit_price: Decimal,
        vat_rate: Decimal,
        total_excl_vat: Decimal,
        vat_amount: Decimal,
        total_incl_vat: Decimal,
    ):
        self.id = id
        self.invoice_id = invoice_id
        self.description = description
        self.quantity = quantity
        self.unit = unit
        self.unit_price = unit_price
        self.vat_rate = vat_rate
        self.total_excl_vat = total_excl_vat
        self.vat_amount = vat_amount
        self.total_incl_vat = total_incl_vat

    @classmethod
    def create(
        cls,
        invoice_id: int,
        description: str,
        quantity: Decimal,
        unit: str | None,
        unit_price: Decimal,
        vat_rate: VatRate,
    ) -> Self:
        """
        Creates a new invoice line and calculates its totals

        Args:
            invoice_id: The ID of the invoice the line belongs to.
            description: The description of the billed item.
            quantity: The billed quantity.
            unit: The unit of the quantity, if any.
            unit_price: The price of one unit excluding VAT.
            vat_rate: The VAT rate of the line.

        Returns:
            The newly created invoice line.

        Raises:
            InvoiceValidationError: Input data validation, or the line total
                has more than 12 digits
        """
        cls._validate(description, unit, quantity, unit_price)

        total_excl_vat = round_amount(quantity * unit_price)
        vat_amount = round_amount(total_excl_vat * vat_rate.rate / 100)
        total_incl_vat = total_excl_vat + vat_amount

        cls._validate_post(total_incl_vat)

        return cls(
            id=None,
            invoice_id=invoice_id,
            description=description,
            quantity=quantity,
            unit=unit,
            unit_price=unit_price,
            vat_rate=vat_rate.rate,
            total_excl_vat=total_excl_vat,
            vat_amount=vat_amount,
            total_incl_vat=total_incl_vat,
        )

    @staticmethod
    def _validate(
        description: str,
        unit: str | None,
        quantity: Decimal,
        unit_price: Decimal,
    ) -> None:
        """
        Validates the fields.

        Raises:
            InvoiceValidationError: Input data validation
        """
        validate_text(
            "Line's description",
            description,
            InvoiceValidationError,
            max_length=200,
        )
        validate_text(
            "Line's unit",
            unit,
            InvoiceValidationError,
            max_length=10,
            required=False,
        )

        validate_decimal(
            "Quantity",
            quantity,
            InvoiceValidationError,
            max_length=10,
            min_value=Decimal("0.01"),
        )
        validate_decimal(
            "Unit price",
            unit_price,
            InvoiceValidationError,
            max_length=12,
            min_value=Decimal(0),
        )

    @staticmethod
    def _validate_post(total_incl_vat: Decimal) -> None:
        """
        Validates the totals calculated by `create`; the total excluding VAT
        and the VAT amount are at most the total including VAT, so they fit
        their place too.

        Raises:
            InvoiceValidationError: If the line total has more than 12 digits
        """
        validate_decimal(
            "Line total",
            total_incl_vat,
            InvoiceValidationError,
            max_length=12,
        )
