URL = "/api/customers"


def test_customer_is_created(client):
    response = client.post(f"{URL}/")

    assert response.status_code == 201
    created_customer = response.json()["data"]
    assert created_customer["id"] is not None
    assert created_customer["is_active"]
