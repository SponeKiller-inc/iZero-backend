from datetime import date
from decimal import Decimal
from typing import Self

from app.domain.invoices.entities.currency import Currency
from app.domain.invoices.entities.invoice_line import InvoiceLine
from app.domain.invoices.exceptions.invoice import InvoiceValidationError
from app.domain.shared.services.decimals import validate_decimal


class Invoice:
    """
    Represents an invoice issued by the supplier (user) to the buyer
    (customer). Its supplier, buyer, payment details and lines are separate
    entities referring to the invoice; the invoice keeps the line totals.

    Attributes:
        id: The invoice ID.
        user_id: The ID of the issuing user (supplier).
        customer_id: The ID of the customer (buyer).
        number: The invoice number, unique per supplier.
        issue_date: The date the invoice is issued.
        send_date: The date the invoice is sent; equals the issue date.
        due_date: The date the invoice is due.
        currency: The ISO 4217 code of the currency of the invoice, e.g. CZK.
        total_excl_vat: Sum of the line totals excluding VAT.
        total_vat: Sum of the VAT amounts of the lines.
        amount_to_pay: Sum of the line totals including VAT.
    """

    def __init__(
        self,
        id: int | None,
        user_id: int,
        customer_id: int,
        number: int,
        issue_date: date,
        send_date: date,
        due_date: date,
        currency: str,
        total_excl_vat: Decimal,
        total_vat: Decimal,
        amount_to_pay: Decimal,
    ):
        self.id = id
        self.user_id = user_id
        self.customer_id = customer_id
        self.number = number
        self.issue_date = issue_date
        self.send_date = send_date
        self.due_date = due_date
        self.currency = currency
        self.total_excl_vat = total_excl_vat
        self.total_vat = total_vat
        self.amount_to_pay = amount_to_pay

    @classmethod
    def create(
        cls,
        user_id: int,
        customer_id: int,
        last_number: int | None,
        issue_date: date,
        due_date: date,
        today: date,
        currency: Currency,
    ) -> Self:
        """
        Creates a new invoice without totals; its number is the next number
        after the supplier's last invoice.

        Args:
            user_id: The ID of the issuing user (supplier).
            customer_id: The ID of the customer (buyer).
            last_number: The number of the supplier's last invoice, None if
                the supplier has no invoice yet.
            issue_date: The date the invoice is issued.
            due_date: The date the invoice is due.
            today: The current date the issue date is compared with.
            currency: The currency of the invoice.

        Returns:
            The newly created invoice.

        Raises:
            InvoiceValidationError: if not valid data
        """
        cls._validate(issue_date, due_date, today)

        return cls(
            id=None,
            user_id=user_id,
            customer_id=customer_id,
            number=(last_number or 0) + 1,
            issue_date=issue_date,
            send_date=issue_date,
            due_date=due_date,
            currency=currency.code.value,
            total_excl_vat=Decimal(0),
            total_vat=Decimal(0),
            amount_to_pay=Decimal(0),
        )

    def calculate_totals(self, lines: list[InvoiceLine]) -> None:
        """
        Calculates the invoice totals as the sums of the line totals.

        Args:
            lines: The lines of the invoice.

        Raises:
            InvoiceValidationError: If the invoice has no line or the amount
                to pay has more than 12 digits.
        """
        total_excl_vat = sum(
            (line.total_excl_vat for line in lines), Decimal(0)
        )
        total_vat = sum((line.vat_amount for line in lines), Decimal(0))
        amount_to_pay = sum(
            (line.total_incl_vat for line in lines), Decimal(0)
        )

        self._validate_post(lines, amount_to_pay)

        self.total_excl_vat = total_excl_vat
        self.total_vat = total_vat
        self.amount_to_pay = amount_to_pay

    @staticmethod
    def _validate(issue_date: date, due_date: date, today: date) -> None:
        """
        Validates the fields.

        Raises:
            InvoiceValidationError: if not valid data
        """
        if issue_date < today:
            raise InvoiceValidationError(
                "Issue date must not be in the past."
            )
        if due_date < issue_date:
            raise InvoiceValidationError(
                "Due date must not be earlier than issue date."
            )

    @staticmethod
    def _validate_post(
        lines: list[InvoiceLine],
        amount_to_pay: Decimal,
    ) -> None:
        """
        Validates the totals calculated by `calculate_totals`; every line
        total is at most the amount to pay, so the line totals fit their
        place too.

        Raises:
            InvoiceValidationError: If the invoice has no line or the amount
                to pay has more than 12 digits.
        """
        if not lines:
            raise InvoiceValidationError(
                "Invoice must have at least one line."
            )
        validate_decimal(
            "Amount to pay",
            amount_to_pay,
            InvoiceValidationError,
            max_length=12,
        )
