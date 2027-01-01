from decimal import Decimal

from httpx import Client

from app.application.seed_data.vat_rates import VAT_RATES


def test_vat_rates_are_retrieved(client: Client):
    response = client.get("/api/lookups/vat-rates")

    assert response.status_code == 200
    assert [
        vat_rate["rate"] for vat_rate in response.json()["data"]
    ] == sorted(
        VAT_RATES,
        key=Decimal,
        reverse=True,
    )
