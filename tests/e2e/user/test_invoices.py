from datetime import UTC, datetime
from decimal import Decimal

import pytest
from httpx import Client
from sqlalchemy.orm import Session

from app.infrastructure.repositories.address.address_type import (
    AlchemyAddressTypeRepository,
)
from app.infrastructure.repositories.bank.bank import AlchemyBankRepository
from app.infrastructure.repositories.lookup.currency import (
    AlchemyCurrencyRepository,
)
from app.infrastructure.repositories.lookup.vat_rate import (
    AlchemyVatRateRepository,
)


@pytest.fixture
def supplier(db: Session) -> dict:
    """Entrepreneur living at the seat of Česká spořitelna."""
    return {
        "name": "Jan Novák",
        "registration_number": "12345679",
        "vat_number": None,
        "is_vat_payer": False,
        "phone_prefix_id": None,
        "phone_number": None,
        "email": None,
        "addresses": [{
            "address_id": AlchemyBankRepository(db).get_by_code(
                "0800"
            ).address_id,
            "address_type_id": AlchemyAddressTypeRepository(db).get_by_type(
                "permanent"
            ).id,
        }],
    }


@pytest.fixture
def buyer(db: Session) -> dict:
    """Entrepreneur living at the seat of Česká spořitelna."""
    return {
        "name": "Petr Svoboda",
        "registration_number": "27082440",
        "vat_number": None,
        "is_vat_payer": False,
        "phone_prefix_id": None,
        "phone_number": None,
        "email": None,
        "addresses": [{
            "address_id": AlchemyBankRepository(db).get_by_code(
                "0800"
            ).address_id,
            "address_type_id": AlchemyAddressTypeRepository(db).get_by_type(
                "permanent"
            ).id,
        }],
    }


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


@pytest.fixture
def invoice(db: Session) -> dict:
    """Invoice issued and due today with one line of 200 CZK + 21 % VAT."""
    today = datetime.now(UTC).date().isoformat()
    return {
        "currency_id": AlchemyCurrencyRepository(db).get_by_code("CZK").id,
        "issue_date": today,
        "due_date": today,
        "lines": [{
            "description": "Konzultace",
            "quantity": "2",
            "unit": "h",
            "unit_price": "100",
            "vat_rate_id": AlchemyVatRateRepository(db).get_by_rate(
                Decimal("21.00")
            ).id,
        }],
    }


def test_invoice_is_created(
    client: Client,
    signed_in_user_id: int,
    supplier: dict,
    buyer: dict,
    bank_account: dict,
    invoice: dict,
):
    user_url = f"/api/users/{signed_in_user_id}"
    client.post(f"{user_url}/person", json={"person": supplier})
    client.post(f"{user_url}/bank-account", json=bank_account)
    customer = client.post(f"{user_url}/customers").json()["data"]
    client.post(
        f"{user_url}/customers/{customer['id']}/person",
        json={"person": buyer},
    )

    response = client.post(
        f"{user_url}/invoices",
        json={**invoice, "customer_id": customer["id"]},
    )

    assert response.status_code == 201
    assert response.json()["data"] == {"number": 1}


def test_user_invoices_are_retrieved(
    client: Client,
    signed_in_user_id: int,
    supplier: dict,
    buyer: dict,
    bank_account: dict,
    invoice: dict,
):
    user_url = f"/api/users/{signed_in_user_id}"
    client.post(f"{user_url}/person", json={"person": supplier})
    client.post(f"{user_url}/bank-account", json=bank_account)
    customer = client.post(f"{user_url}/customers").json()["data"]
    client.post(
        f"{user_url}/customers/{customer['id']}/person",
        json={"person": buyer},
    )
    created_invoice = client.post(
        f"{user_url}/invoices",
        json={**invoice, "customer_id": customer["id"]},
    ).json()["data"]

    response = client.get(f"{user_url}/invoices")

    assert response.status_code == 200
    assert response.json()["data"] == [{
        "number": created_invoice["number"],
        "issue_date": invoice["issue_date"],
        "due_date": invoice["due_date"],
    }]


def test_customer_invoices_are_retrieved(
    client: Client,
    signed_in_user_id: int,
    supplier: dict,
    buyer: dict,
    bank_account: dict,
    invoice: dict,
):
    user_url = f"/api/users/{signed_in_user_id}"
    client.post(f"{user_url}/person", json={"person": supplier})
    client.post(f"{user_url}/bank-account", json=bank_account)
    customer = client.post(f"{user_url}/customers").json()["data"]
    client.post(
        f"{user_url}/customers/{customer['id']}/person",
        json={"person": buyer},
    )
    created_invoice = client.post(
        f"{user_url}/invoices",
        json={**invoice, "customer_id": customer["id"]},
    ).json()["data"]

    response = client.get(
        f"{user_url}/customers/{customer['id']}/invoices"
    )

    assert response.status_code == 200
    assert response.json()["data"] == [{
        "number": created_invoice["number"],
        "issue_date": invoice["issue_date"],
        "due_date": invoice["due_date"],
    }]


def test_invoice_is_retrieved(
    client: Client,
    signed_in_user_id: int,
    supplier: dict,
    buyer: dict,
    bank_account: dict,
    invoice: dict,
):
    user_url = f"/api/users/{signed_in_user_id}"
    client.post(f"{user_url}/person", json={"person": supplier})
    client.post(f"{user_url}/bank-account", json=bank_account)
    customer = client.post(f"{user_url}/customers").json()["data"]
    client.post(
        f"{user_url}/customers/{customer['id']}/person",
        json={"person": buyer},
    )
    created_invoice = client.post(
        f"{user_url}/invoices",
        json={**invoice, "customer_id": customer["id"]},
    ).json()["data"]

    response = client.get(
        f"{user_url}/invoices/{created_invoice['number']}"
    )

    assert response.status_code == 200
    retrieved_invoice = response.json()["data"]
    assert retrieved_invoice["number"] == created_invoice["number"]
    assert retrieved_invoice["customer_id"] == customer["id"]
    assert retrieved_invoice["supplier"]["name"] == "Jan Novák"
    assert retrieved_invoice["buyer"]["name"] == "Petr Svoboda"
    assert retrieved_invoice["amount_to_pay"] == "242.00"


def test_invoice_document_is_retrieved(
    client: Client,
    signed_in_user_id: int,
    supplier: dict,
    buyer: dict,
    bank_account: dict,
    invoice: dict,
):
    user_url = f"/api/users/{signed_in_user_id}"
    client.post(f"{user_url}/person", json={"person": supplier})
    client.post(f"{user_url}/bank-account", json=bank_account)
    customer = client.post(f"{user_url}/customers").json()["data"]
    client.post(
        f"{user_url}/customers/{customer['id']}/person",
        json={"person": buyer},
    )
    created_invoice = client.post(
        f"{user_url}/invoices",
        json={**invoice, "customer_id": customer["id"]},
    ).json()["data"]

    response = client.get(
        f"{user_url}/invoices/{created_invoice['number']}/document"
    )

    assert response.status_code == 200
    assert response.headers["content-type"] == "application/pdf"
    assert response.content.startswith(b"%PDF")
