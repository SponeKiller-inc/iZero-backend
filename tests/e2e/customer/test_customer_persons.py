import pytest

from app.infrastructure.repositories.lookup.legal_form import (
    AlchemyLegalFormRepository,
)

URL = "/api/customers"


@pytest.fixture
def customer_id(client) -> int:
    return client.post(f"{URL}/").json()["data"]["id"]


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
def company(db, natural_person) -> dict:
    """Company with the seeded legal form s.r.o."""
    legal_form = AlchemyLegalFormRepository(db).get_by_code("s.r.o.")
    return {
        "name": "Novák s.r.o.",
        "legal_form_id": legal_form.id,
        "registration_number": "12345679",
        "vat_number": None,
        "is_vat_payer": False,
        "representative": natural_person,
        "phone_prefix_id": None,
        "phone_number": None,
        "email": None,
        "addresses": [],
    }


def test_natural_person_is_added(client, customer_id, natural_person):
    response = client.post(
        f"{URL}/{customer_id}/person",
        json={"person": natural_person},
    )

    assert response.status_code == 201
    added_person = response.json()["data"]
    assert added_person["person_type"] == "natural_person"
    assert added_person["natural_person"]["first_name"] == "Jan"


def test_entrepreneur_is_added(client, customer_id, entrepreneur):
    response = client.post(
        f"{URL}/{customer_id}/person",
        json={"person": entrepreneur},
    )

    assert response.status_code == 201
    added_person = response.json()["data"]
    assert added_person["person_type"] == "entrepreneur"
    assert added_person["entrepreneur"]["name"] == "Jan Novák"


def test_company_is_added(client, customer_id, company):
    response = client.post(
        f"{URL}/{customer_id}/person",
        json={"person": company},
    )

    assert response.status_code == 201
    added_person = response.json()["data"]
    assert added_person["person_type"] == "company"
    assert added_person["company"]["name"] == "Novák s.r.o."
    assert added_person["company"]["representative"]["first_name"] == "Jan"


def test_natural_person_is_retrieved(client, customer_id, natural_person):
    added_person = client.post(
        f"{URL}/{customer_id}/person",
        json={"person": natural_person},
    ).json()["data"]

    response = client.get(f"{URL}/{customer_id}/person")

    assert response.status_code == 200
    assert response.json()["data"] == added_person


def test_entrepreneur_is_retrieved(client, customer_id, entrepreneur):
    added_person = client.post(
        f"{URL}/{customer_id}/person",
        json={"person": entrepreneur},
    ).json()["data"]

    response = client.get(f"{URL}/{customer_id}/person")

    assert response.status_code == 200
    assert response.json()["data"] == added_person


def test_company_is_retrieved(client, customer_id, company):
    added_person = client.post(
        f"{URL}/{customer_id}/person",
        json={"person": company},
    ).json()["data"]

    response = client.get(f"{URL}/{customer_id}/person")

    assert response.status_code == 200
    assert response.json()["data"] == added_person


def test_natural_person_is_changed(client, customer_id, natural_person):
    added_person = client.post(
        f"{URL}/{customer_id}/person",
        json={"person": natural_person},
    ).json()["data"]

    response = client.put(
        f"{URL}/{customer_id}/person",
        json={"person": {**natural_person, "first_name": "Petr"}},
    )

    assert response.status_code == 200
    changed_person = response.json()["data"]
    assert changed_person["id"] == added_person["id"]
    assert changed_person["natural_person"]["first_name"] == "Petr"


def test_entrepreneur_is_changed(client, customer_id, entrepreneur):
    added_person = client.post(
        f"{URL}/{customer_id}/person",
        json={"person": entrepreneur},
    ).json()["data"]

    response = client.put(
        f"{URL}/{customer_id}/person",
        json={"person": {**entrepreneur, "name": "Petr Novák"}},
    )

    assert response.status_code == 200
    changed_person = response.json()["data"]
    assert changed_person["id"] == added_person["id"]
    assert changed_person["entrepreneur"]["name"] == "Petr Novák"


def test_company_is_changed(client, customer_id, company):
    added_person = client.post(
        f"{URL}/{customer_id}/person",
        json={"person": company},
    ).json()["data"]

    response = client.put(
        f"{URL}/{customer_id}/person",
        json={
            "person": {
                **company,
                "name": "Svoboda s.r.o.",
                "representative": {
                    **company["representative"],
                    "first_name": "Petr",
                },
            }
        },
    )

    assert response.status_code == 200
    changed_person = response.json()["data"]
    assert changed_person["id"] == added_person["id"]
    assert changed_person["company"]["name"] == "Svoboda s.r.o."
    assert (
        changed_person["company"]["representative"]["first_name"] == "Petr"
    )
