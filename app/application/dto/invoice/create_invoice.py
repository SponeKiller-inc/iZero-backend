from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass(frozen=True)
class InvoiceLineIn:
    """DTO carrying one invoice line as submitted; totals are calculated."""
    description: str
    quantity: Decimal
    unit: str | None
    unit_price: Decimal
    vat_rate_id: int

@dataclass(frozen=True)
class CreateInvoiceIn:
    """
    Input DTO for CreateInvoice use-case; number, send date, party details
    and totals are never accepted from the input.
    """
    user_id: int
    customer_id: int
    currency_id: int
    issue_date: date
    due_date: date
    lines: list[InvoiceLineIn]

@dataclass(frozen=True)
class CreateInvoiceOut:
    """DTO carrying the number assigned to the created invoice."""
    number: int
