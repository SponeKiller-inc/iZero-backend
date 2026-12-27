import pytest

from app.infrastructure.repositories.bank.bank import AlchemyBankRepository

URL = "/api/customers"
BANK_ACCOUNT = {
    "owner_name": "Jan Novák",
    "account_prefix": "000019",
    "account_number": "2000145399",
    "iban": "CZ6508000000192000145399",
}


@pytest.fixture
def customer_id(client) -> int:
    return client.post(f"{URL}/").json()["data"]["id"]


@pytest.fixture
def bank_account(db) -> dict:
    """Account of Česká spořitelna, a seeded bank."""
    bank = AlchemyBankRepository(db).get_by_code("0800")
    return {"bank_id": bank.id, **BANK_ACCOUNT}


def test_bank_account_is_added(client, customer_id, bank_account):
    response = client.post(
        f"{URL}/{customer_id}/bank-account",
        json=bank_account,
    )

    assert response.status_code == 201
    added_bank_account = response.json()["data"]
    assert added_bank_account["owner_name"] == "Jan Novák"
    assert added_bank_account["bank"]["id"] == bank_account["bank_id"]


def test_bank_account_is_retrieved(client, customer_id, bank_account):
    added_bank_account = client.post(
        f"{URL}/{customer_id}/bank-account",
        json=bank_account,
    ).json()["data"]

    response = client.get(f"{URL}/{customer_id}/bank-account")

    assert response.status_code == 200
    assert response.json()["data"] == added_bank_account


def test_bank_account_is_changed(
    client,
    customer_id,
    bank_account,
):
    added_bank_account = client.post(
        f"{URL}/{customer_id}/bank-account",
        json=bank_account,
    ).json()["data"]

    response = client.put(
        f"{URL}/{customer_id}/bank-account",
        json={**bank_account, "owner_name": "Petr Novák"},
    )

    assert response.status_code == 200
    changed_bank_account = response.json()["data"]
    assert changed_bank_account["id"] == added_bank_account["id"]
    assert changed_bank_account["owner_name"] == "Petr Novák"
