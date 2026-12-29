from sqlalchemy.orm import Session

from app.domain.customers.entities.customer import Customer
from app.infrastructure.repositories.customer.customer import (
    AlchemyCustomerRepository,
)


def test_get_by_ids(db: Session):
    customer_repository = AlchemyCustomerRepository(db)
    first_customer = customer_repository.save(Customer.create())
    second_customer = customer_repository.save(Customer.create())

    customers = customer_repository.get_by_ids(
        [first_customer.id, second_customer.id]
    )

    assert [customer.id for customer in customers] == [
        first_customer.id,
        second_customer.id,
    ]
