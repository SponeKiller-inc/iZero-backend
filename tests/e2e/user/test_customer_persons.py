import pytest
from httpx import Client
from sqlalchemy.orm import Session

from app.infrastructure.repositories.lookup.legal_form import (
    AlchemyLegalFormRepository,
)


@pytest.fixture
def natural_person() -> dict:
    return {
        "first_name": "Jan",
        "last_name": "Novák",
        "date_of_birth": "1990-01-01",
        "title_ids": [],
        "phone_prefix_id": None,
        "phone_number": None,
        "email": None,
        "addresses": [],
    }


@pytest.fixture
def entrepreneur() -> dict:
    return {
        "name": "Jan Novák",
        "registration_number": "12345679",
        "vat_number": None,
        "is_vat_payer": False,
        "phone_prefix_id": None,
        "phone_number": None,
        "email": None,
        "addresses": [],
    }


@pytest.fixture
def company(db: Session, natural_person: dict) -> dict:
    return {
        "name": "Novák s.r.o.",
        "legal_form_id": (
            AlchemyLegalFormRepository(db).get_by_code("s.r.o.").id
        ),
        "registration_number": "12345679",
        "vat_number": None,
        "is_vat_payer": False,
        "representative": natural_person,
        "phone_prefix_id": None,
        "phone_number": None,
        "email": None,
        "addresses": [],
    }


def test_customer_natural_person_is_added(
    client: Client,
    signed_in_user_id: int,
    natural_person: dict,
):
    customer = client.post(
        f"/api/users/{signed_in_user_id}/customers"
    ).json()["data"]
    url = (
        f"/api/users/{signed_in_user_id}/customers/{customer['id']}"
        "/person"
    )

    response = client.post(url, json={"person": natural_person})

    assert response.status_code == 204


def test_customer_entrepreneur_is_added(
    client: Client,
    signed_in_user_id: int,
    entrepreneur: dict,
):
    customer = client.post(
        f"/api/users/{signed_in_user_id}/customers"
    ).json()["data"]
    url = (
        f"/api/users/{signed_in_user_id}/customers/{customer['id']}"
        "/person"
    )

    response = client.post(url, json={"person": entrepreneur})

    assert response.status_code == 204


def test_customer_company_is_added(
    client: Client,
    signed_in_user_id: int,
    company: dict,
):
    customer = client.post(
        f"/api/users/{signed_in_user_id}/customers"
    ).json()["data"]
    url = (
        f"/api/users/{signed_in_user_id}/customers/{customer['id']}"
        "/person"
    )

    response = client.post(url, json={"person": company})

    assert response.status_code == 204


def test_customer_natural_person_is_retrieved(
    client: Client,
    signed_in_user_id: int,
    natural_person: dict,
):
    customer = client.post(
        f"/api/users/{signed_in_user_id}/customers"
    ).json()["data"]
    url = (
        f"/api/users/{signed_in_user_id}/customers/{customer['id']}"
        "/person"
    )
    client.post(url, json={"person": natural_person})

    response = client.get(url)

    assert response.status_code == 200
    retrieved_person = response.json()["data"]
    assert retrieved_person["person_type"] == "natural_person"
    assert retrieved_person["natural_person"]["first_name"] == "Jan"


def test_customer_entrepreneur_is_retrieved(
    client: Client,
    signed_in_user_id: int,
    entrepreneur: dict,
):
    customer = client.post(
        f"/api/users/{signed_in_user_id}/customers"
    ).json()["data"]
    url = (
        f"/api/users/{signed_in_user_id}/customers/{customer['id']}"
        "/person"
    )
    client.post(url, json={"person": entrepreneur})

    response = client.get(url)

    assert response.status_code == 200
    retrieved_person = response.json()["data"]
    assert retrieved_person["person_type"] == "entrepreneur"
    assert retrieved_person["entrepreneur"]["name"] == "Jan Novák"


def test_customer_company_is_retrieved(
    client: Client,
    signed_in_user_id: int,
    company: dict,
):
    customer = client.post(
        f"/api/users/{signed_in_user_id}/customers"
    ).json()["data"]
    url = (
        f"/api/users/{signed_in_user_id}/customers/{customer['id']}"
        "/person"
    )
    client.post(url, json={"person": company})

    response = client.get(url)

    assert response.status_code == 200
    retrieved_person = response.json()["data"]
    assert retrieved_person["person_type"] == "company"
    assert retrieved_person["company"]["name"] == "Novák s.r.o."


def test_customer_natural_person_is_changed(
    client: Client,
    signed_in_user_id: int,
    natural_person: dict,
):
    customer = client.post(
        f"/api/users/{signed_in_user_id}/customers"
    ).json()["data"]
    url = (
        f"/api/users/{signed_in_user_id}/customers/{customer['id']}"
        "/person"
    )
    client.post(url, json={"person": natural_person})

    response = client.put(
        url,
        json={"person": {**natural_person, "first_name": "Petr"}},
    )

    assert response.status_code == 204


def test_customer_entrepreneur_is_changed(
    client: Client,
    signed_in_user_id: int,
    entrepreneur: dict,
):
    customer = client.post(
        f"/api/users/{signed_in_user_id}/customers"
    ).json()["data"]
    url = (
        f"/api/users/{signed_in_user_id}/customers/{customer['id']}"
        "/person"
    )
    client.post(url, json={"person": entrepreneur})

    response = client.put(
        url,
        json={"person": {**entrepreneur, "name": "Petr Novák"}},
    )

    assert response.status_code == 204


def test_customer_company_is_changed(
    client: Client,
    signed_in_user_id: int,
    company: dict,
):
    customer = client.post(
        f"/api/users/{signed_in_user_id}/customers"
    ).json()["data"]
    url = (
        f"/api/users/{signed_in_user_id}/customers/{customer['id']}"
        "/person"
    )
    client.post(url, json={"person": company})

    response = client.put(
        url,
        json={"person": {**company, "name": "Svoboda s.r.o."}},
    )

    assert response.status_code == 204
