from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass(frozen=True)
class PartyAddressOut:
    """DTO carrying the address of an invoice party."""
    street: str
    city: str
    postal_code: str
    country: str

@dataclass(frozen=True)
class InvoicePartyOut:
    """DTO carrying the details of the supplier or the buyer."""
    name: str
    registration_number: str | None
    vat_number: str | None
    address: PartyAddressOut

@dataclass(frozen=True)
class PaymentDetailsOut:
    """DTO carrying the supplier's banking details of an invoice."""
    bank_name: str
    account_prefix: str
    account_number: str
    bank_code: str
    iban: str

@dataclass(frozen=True)
class InvoiceLineOut:
    """DTO carrying one invoice line with its calculated totals."""
    description: str
    quantity: Decimal
    unit: str | None
    unit_price: Decimal
    vat_rate: Decimal
    total_excl_vat: Decimal
    vat_amount: Decimal
    total_incl_vat: Decimal

@dataclass(frozen=True)
class InvoiceOut:
    """DTO carrying the invoice data with its lines and amounts."""
    number: int
    customer_id: int
    issue_date: date
    send_date: date
    due_date: date
    currency: str
    supplier: InvoicePartyOut
    buyer: InvoicePartyOut
    payment_details: PaymentDetailsOut
    lines: list[InvoiceLineOut]
    total_excl_vat: Decimal
    total_vat: Decimal
    amount_to_pay: Decimal

@dataclass(frozen=True)
class InvoiceSummaryOut:
    """DTO carrying one invoice of an invoice list."""
    number: int
    issue_date: date
    due_date: date

@dataclass(frozen=True)
class InvoiceDocumentOut:
    """DTO carrying the printable document of an invoice."""
    filename: str
    content: bytes
