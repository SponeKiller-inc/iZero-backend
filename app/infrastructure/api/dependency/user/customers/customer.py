from fastapi import Depends
from sqlalchemy.orm import Session

from app.application.use_cases.customers.create_customer import CreateCustomer
from app.application.use_cases.customers.disable_customer import DisableCustomer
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
from app.infrastructure.api.dependency.customer.customer import (
    get_create_customer,
    get_disable_customer,
    get_retrieve_customers,
)
from app.infrastructure.database.session import get_db
from app.infrastructure.repositories.user.user_customer import (
    AlchemyUserCustomerRepository,
)


def get_create_user_customer(
    db: Session = Depends(get_db),
    create_customer: CreateCustomer = Depends(get_create_customer),
) -> CreateUserCustomer:
    return CreateUserCustomer(
        AlchemyUserCustomerRepository(db),
        create_customer,
    )


def get_retrieve_user_customers(
    db: Session = Depends(get_db),
    retrieve_customers: RetrieveCustomers = Depends(get_retrieve_customers),
) -> RetrieveUserCustomers:
    return RetrieveUserCustomers(
        AlchemyUserCustomerRepository(db),
        retrieve_customers,
    )


def get_delete_user_customer(
    db: Session = Depends(get_db),
    disable_customer: DisableCustomer = Depends(get_disable_customer),
) -> DeleteUserCustomer:
    return DeleteUserCustomer(
        AlchemyUserCustomerRepository(db),
        disable_customer,
    )
