import pytest
from sqlalchemy.orm import Session

from app.application.use_cases.customers.create_customer import (
    CreateCustomer,
)
from app.application.use_cases.customers.disable_customer import (
    DisableCustomer,
)
from app.application.use_cases.customers.retrieve_customer import (
    RetrieveCustomer,
)
from app.application.use_cases.customers.retrieve_customers import (
    RetrieveCustomers,
)
from app.infrastructure.repositories.customer.customer import (
    AlchemyCustomerRepository,
)

pytestmark = pytest.mark.usefixtures("authorized")


def test_create_customer(db: Session):
    customer_repository = AlchemyCustomerRepository(db)

    created_customer = CreateCustomer(
        customer_repository,
        RetrieveCustomer(customer_repository),
    ).execute()

    assert created_customer.id is not None
    assert created_customer.is_active


def test_retrieve_customer(db: Session):
    customer_repository = AlchemyCustomerRepository(db)
    created_customer = CreateCustomer(
        customer_repository,
        RetrieveCustomer(customer_repository),
    ).execute()

    retrieved_customer = RetrieveCustomer(customer_repository).execute(
        created_customer.id
    )

    assert retrieved_customer == created_customer


def test_retrieve_customers(db: Session):
    customer_repository = AlchemyCustomerRepository(db)
    created_customer = CreateCustomer(
        customer_repository,
        RetrieveCustomer(customer_repository),
    ).execute()

    retrieved_customers = RetrieveCustomers(customer_repository).execute(
        [created_customer.id]
    )

    assert retrieved_customers == [created_customer]


def test_disable_customer(db: Session):
    customer_repository = AlchemyCustomerRepository(db)
    created_customer = CreateCustomer(
        customer_repository,
        RetrieveCustomer(customer_repository),
    ).execute()

    DisableCustomer(customer_repository).execute(created_customer.id)

    assert not customer_repository.get(created_customer.id).is_active
