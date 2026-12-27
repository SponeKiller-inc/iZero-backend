import pytest

from app.domain.customers.entities.customer import Customer
from app.domain.customers.exceptions.customer import CustomerInactiveError


def test_created_customer_is_active():
    customer = Customer.create()

    assert customer.id is None
    assert customer.is_active


def test_disable_deactivates_customer():
    customer = Customer(id=1)

    customer.disable()

    assert not customer.is_active


def test_disabled_customer_cannot_be_disabled_again():
    customer = Customer(id=1)

    customer.disable()

    with pytest.raises(CustomerInactiveError):
        customer.disable()
