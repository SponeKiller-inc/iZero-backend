from decimal import Decimal

from app.domain.invoices.entities.invoice_line import InvoiceLine
from app.domain.invoices.entities.vat_rate import VatRate


def test_create_invoice_line_calculates_totals():
    invoice_line = InvoiceLine.create(
        invoice_id=1,
        description="Konzultace",
        quantity=Decimal("2.00"),
        unit="h",
        unit_price=Decimal("100.00"),
        vat_rate=VatRate(1, Decimal("21.00")),
    )

    assert invoice_line.total_excl_vat == Decimal("200.00")
    assert invoice_line.vat_amount == Decimal("42.00")
    assert invoice_line.total_incl_vat == Decimal("242.00")
