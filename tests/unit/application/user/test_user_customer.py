import pytest
from sqlalchemy.orm import Session

from app.application.dto.user.user_customer import UserCustomerIn
from app.application.use_cases.customers.create_customer import CreateCustomer
from app.application.use_cases.customers.disable_customer import DisableCustomer
from app.application.use_cases.customers.retrieve_customer import (
    RetrieveCustomer,
)
from app.application.use_cases.customers.retrieve_customers import (
    RetrieveCustomers,
)
from app.application.use_cases.users.create_user_customer import (
    CreateUserCustomer,
)
from app.application.use_cases.users.delete_user_customer import (
    DeleteUserCustomer,
)
from app.application.use_cases.users.retrieve_user_customers import (
    RetrieveUserCustomers,
)
from app.infrastructure.repositories.customer.customer import (
    AlchemyCustomerRepository,
)
from app.infrastructure.repositories.user.user_customer import (
    AlchemyUserCustomerRepository,
)

pytestmark = pytest.mark.usefixtures("authorized")


def test_create_user_customer(db: Session, signed_in_user_id: int):
    customer_repository = AlchemyCustomerRepository(db)
    customer = CreateUserCustomer(
        AlchemyUserCustomerRepository(db),
        CreateCustomer(
            customer_repository,
            RetrieveCustomer(customer_repository),
        ),
    ).execute(signed_in_user_id)

    assert customer.id is not None
    assert customer.is_active


def test_retrieve_user_customers(db: Session, signed_in_user_id: int):
    customer_repository = AlchemyCustomerRepository(db)
    customer = CreateUserCustomer(
        AlchemyUserCustomerRepository(db),
        CreateCustomer(
            customer_repository,
            RetrieveCustomer(customer_repository),
        ),
    ).execute(signed_in_user_id)

    user_customers = RetrieveUserCustomers(
        AlchemyUserCustomerRepository(db),
        RetrieveCustomers(customer_repository),
    ).execute(signed_in_user_id)

    assert user_customers == [customer]


def test_delete_user_customer(db: Session, signed_in_user_id: int):
    customer_repository = AlchemyCustomerRepository(db)
    customer = CreateUserCustomer(
        AlchemyUserCustomerRepository(db),
        CreateCustomer(
            customer_repository,
            RetrieveCustomer(customer_repository),
        ),
    ).execute(signed_in_user_id)

    DeleteUserCustomer(
        AlchemyUserCustomerRepository(db),
        DisableCustomer(customer_repository),
    ).execute(UserCustomerIn(signed_in_user_id, customer.id))

    assert not customer_repository.get(customer.id).is_active
