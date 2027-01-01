
from app.domain.invoices.entities.currency import Currency
from app.domain.invoices.value_objects.currency_code import CurrencyCode


def test_create_currency():
    currency = Currency.create(CurrencyCode("CZK"))

    assert currency.code.value == "CZK"
