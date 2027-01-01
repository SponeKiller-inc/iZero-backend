from datetime import date
from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class InvoiceLineSchemaIn(BaseModel):
    """Schema carrying one line of the invoice to create."""

    description: str
    quantity: Decimal
    unit: str | None = None
    unit_price: Decimal
    vat_rate_id: int


class InvoiceSchemaIn(BaseModel):
    """
    Schema carrying the invoice to create.
    """

    customer_id: int
    currency_id: int
    issue_date: date
    due_date: date
    lines: list[InvoiceLineSchemaIn]


class InvoiceNumberSchemaOut(BaseModel):
    """Schema carrying the number assigned to the created invoice."""

    model_config = ConfigDict(from_attributes=True)

    number: int


class PartyAddressSchemaOut(BaseModel):
    """Schema carrying the address of an invoice party."""

    model_config = ConfigDict(from_attributes=True)

    street: str
    city: str
    postal_code: str
    country: str


class InvoicePartySchemaOut(BaseModel):
    """Schema carrying the details of the supplier or the buyer."""

    model_config = ConfigDict(from_attributes=True)

    name: str
    registration_number: str | None
    vat_number: str | None
    address: PartyAddressSchemaOut


class PaymentDetailsSchemaOut(BaseModel):
    """Schema carrying the supplier's banking details of an invoice."""

    model_config = ConfigDict(from_attributes=True)

    bank_name: str
    account_prefix: str
    account_number: str
    bank_code: str
    iban: str


class InvoiceLineSchemaOut(BaseModel):
    """Schema carrying one invoice line with its calculated totals."""

    model_config = ConfigDict(from_attributes=True)

    description: str
    quantity: Decimal
    unit: str | None
    unit_price: Decimal
    vat_rate: Decimal
    total_excl_vat: Decimal
    vat_amount: Decimal
    total_incl_vat: Decimal


class InvoiceSchemaOut(BaseModel):
    """Schema carrying the invoice data with its lines and amounts."""

    model_config = ConfigDict(from_attributes=True)

    number: int
    customer_id: int
    issue_date: date
    send_date: date
    due_date: date
    currency: str
    supplier: InvoicePartySchemaOut
    buyer: InvoicePartySchemaOut
    payment_details: PaymentDetailsSchemaOut
    lines: list[InvoiceLineSchemaOut]
    total_excl_vat: Decimal
    total_vat: Decimal
    amount_to_pay: Decimal


class InvoiceSummarySchemaOut(BaseModel):
    """Schema carrying one invoice of an invoice list."""

    model_config = ConfigDict(from_attributes=True)

    number: int
    issue_date: date
    due_date: date
