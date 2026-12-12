from fastapi import Depends
from sqlalchemy.orm import Session

from app.application.use_cases.customers.create_customer import (
    CreateCustomer,
)
from app.application.use_cases.customers.retrieve_customer import (
    RetrieveCustomer,
)
from app.domain.customers.repositories.customer import CustomerRepository
from app.infrastructure.database.session import get_db
from app.infrastructure.repositories.customer.customer import (
    AlchemyCustomerRepository,
)


def get_customer_repository(
    db: Session = Depends(get_db),
) -> CustomerRepository:
    return AlchemyCustomerRepository(db)


def get_retrieve_customer(
    customer_repository: CustomerRepository = Depends(
        get_customer_repository
    ),
) -> RetrieveCustomer:
    return RetrieveCustomer(customer_repository)


def get_create_customer(
    customer_repository: CustomerRepository = Depends(
        get_customer_repository
    ),
    retrieve_customer: RetrieveCustomer = Depends(get_retrieve_customer),
) -> CreateCustomer:
    return CreateCustomer(customer_repository, retrieve_customer)
