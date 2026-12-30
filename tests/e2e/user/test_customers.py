from httpx import Client


def test_customer_is_created(client: Client, signed_in_user_id: int):
    response = client.post(f"/api/users/{signed_in_user_id}/customers")

    assert response.status_code == 201
    created_customer = response.json()["data"]
    assert created_customer["id"] is not None
    assert created_customer["is_active"]


def test_customers_are_retrieved(client: Client, signed_in_user_id: int):
    created_customer = client.post(
        f"/api/users/{signed_in_user_id}/customers"
    ).json()["data"]

    response = client.get(f"/api/users/{signed_in_user_id}/customers")

    assert response.status_code == 200
    assert response.json()["data"] == [created_customer]


def test_customer_is_deleted(client: Client, signed_in_user_id: int):
    customer = client.post(
        f"/api/users/{signed_in_user_id}/customers"
    ).json()["data"]

    response = client.delete(
        f"/api/users/{signed_in_user_id}/customers/{customer['id']}"
    )

    assert response.status_code == 204
