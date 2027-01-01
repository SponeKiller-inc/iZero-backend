from decimal import Decimal

from app.domain.invoices.entities.vat_rate import VatRate


def test_create_vat_rate():
    vat_rate = VatRate.create(Decimal("21.00"))

    assert vat_rate.rate == Decimal("21.00")
