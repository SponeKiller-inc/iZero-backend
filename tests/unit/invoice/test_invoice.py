from datetime import date
from decimal import Decimal

from app.domain.invoices.entities.currency import Currency
from app.domain.invoices.entities.invoice import Invoice
from app.domain.invoices.entities.invoice_line import InvoiceLine
from app.domain.invoices.entities.vat_rate import VatRate
from app.domain.invoices.value_objects.currency_code import CurrencyCode


def test_create_invoice_sets_send_date_to_issue_date():
    invoice = Invoice.create(
        user_id=1,
        customer_id=2,
        last_number=None,
        issue_date=date(2026, 12, 10),
        due_date=date(2026, 12, 31),
        today=date(2026, 12, 3),
        currency=Currency(1, CurrencyCode("CZK")),
    )

    assert invoice.send_date == date(2026, 12, 10)


def test_calculate_totals_sums_line_totals():
    invoice = Invoice.create(
        user_id=1,
        customer_id=2,
        last_number=None,
        issue_date=date(2026, 12, 3),
        due_date=date(2026, 12, 3),
        today=date(2026, 12, 3),
        currency=Currency(1, CurrencyCode("CZK")),
    )

    invoice.calculate_totals([
        InvoiceLine.create(
            invoice_id=1,
            description="Konzultace",
            quantity=Decimal("2.00"),
            unit="h",
            unit_price=Decimal("100.00"),
            vat_rate=VatRate(1, Decimal("21.00")),
        ),
    ])

    assert invoice.total_excl_vat == Decimal("200.00")
    assert invoice.total_vat == Decimal("42.00")
    assert invoice.amount_to_pay == Decimal("242.00")


def test_create_invoice_numbers_after_last_number():
    invoice = Invoice.create(
        user_id=1,
        customer_id=2,
        last_number=7,
        issue_date=date(2026, 12, 3),
        due_date=date(2026, 12, 3),
        today=date(2026, 12, 3),
        currency=Currency(1, CurrencyCode("CZK")),
    )

    assert invoice.number == 8
