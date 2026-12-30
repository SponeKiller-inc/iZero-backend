from sqlalchemy.orm import Session

from app.domain.customers.entities.customer import Customer
from app.domain.users.entities.user_customer import UserCustomer
from app.infrastructure.repositories.customer.customer import (
    AlchemyCustomerRepository,
)
from app.infrastructure.repositories.user.user_customer import (
    AlchemyUserCustomerRepository,
)


def test_save(db: Session, signed_in_user_id: int):
    customer = AlchemyCustomerRepository(db).save(Customer.create())

    user_customer = AlchemyUserCustomerRepository(db).save(
        UserCustomer.assign(signed_in_user_id, customer.id)
    )

    assert user_customer.id is not None
    assert user_customer.user_id == signed_in_user_id
    assert user_customer.customer_id == customer.id


def test_get(db: Session, signed_in_user_id: int):
    customer = AlchemyCustomerRepository(db).save(Customer.create())
    user_customer_repository = AlchemyUserCustomerRepository(db)
    saved_user_customer = user_customer_repository.save(
        UserCustomer.assign(signed_in_user_id, customer.id)
    )

    user_customer = user_customer_repository.get(
        signed_in_user_id,
        customer.id,
    )

    assert user_customer.id == saved_user_customer.id


def test_get_by_user_id(db: Session, signed_in_user_id: int):
    customer = AlchemyCustomerRepository(db).save(Customer.create())
    user_customer_repository = AlchemyUserCustomerRepository(db)
    saved_user_customer = user_customer_repository.save(
        UserCustomer.assign(signed_in_user_id, customer.id)
    )

    user_customers = user_customer_repository.get_by_user_id(
        signed_in_user_id
    )

    assert [user_customer.id for user_customer in user_customers] == [
        saved_user_customer.id
    ]
