import pytest
from httpx import Client
from sqlalchemy.orm import Session

from app.infrastructure.repositories.bank.bank import AlchemyBankRepository


@pytest.fixture
def bank_account(db: Session) -> dict:
    """Account of Česká spořitelna, a seeded bank."""
    return {
        "bank_id": AlchemyBankRepository(db).get_by_code("0800").id,
        "owner_name": "Jan Novák",
        "account_prefix": "000019",
        "account_number": "2000145399",
        "iban": "CZ6508000000192000145399",
    }


def test_customer_bank_account_is_added(
    client: Client,
    signed_in_user_id: int,
    bank_account: dict,
):
    customer = client.post(
        f"/api/users/{signed_in_user_id}/customers"
    ).json()["data"]
    url = (
        f"/api/users/{signed_in_user_id}/customers/{customer['id']}"
        "/bank-account"
    )

    response = client.post(url, json=bank_account)

    assert response.status_code == 204


def test_customer_bank_account_is_retrieved(
    client: Client,
    signed_in_user_id: int,
    bank_account: dict,
):
    customer = client.post(
        f"/api/users/{signed_in_user_id}/customers"
    ).json()["data"]
    url = (
        f"/api/users/{signed_in_user_id}/customers/{customer['id']}"
        "/bank-account"
    )
    client.post(url, json=bank_account)

    response = client.get(url)

    assert response.status_code == 200
    retrieved_bank_account = response.json()["data"]
    assert retrieved_bank_account["owner_name"] == "Jan Novák"
    assert retrieved_bank_account["bank"]["id"] == bank_account["bank_id"]


def test_customer_bank_account_is_changed(
    client: Client,
    signed_in_user_id: int,
    bank_account: dict,
):
    customer = client.post(
        f"/api/users/{signed_in_user_id}/customers"
    ).json()["data"]
    url = (
        f"/api/users/{signed_in_user_id}/customers/{customer['id']}"
        "/bank-account"
    )
    client.post(url, json=bank_account)

    response = client.put(
        url,
        json={**bank_account, "owner_name": "Petr Novák"},
    )

    assert response.status_code == 204
