from httpx import Client

from app.application.seed_data.currencies import CURRENCIES


def test_currencies_are_retrieved(client: Client):
    response = client.get("/api/lookups/currencies")

    assert response.status_code == 200
    assert [
        currency["code"] for currency in response.json()["data"]
    ] == sorted(CURRENCIES)
