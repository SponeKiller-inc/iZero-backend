from fastapi import Depends
from sqlalchemy.orm import Session

from app.application.use_cases.customers.add_customer_person import (
    AddCustomerPerson,
)
from app.application.use_cases.customers.change_customer_person import (
    ChangeCustomerPerson,
)
from app.application.use_cases.customers.retrieve_customer_person import (
    RetrieveCustomerPerson,
)
from app.application.use_cases.users.add_user_customer_person import (
    AddUserCustomerPerson,
)
from app.application.use_cases.users.change_user_customer_person import (
    ChangeUserCustomerPerson,
)
from app.application.use_cases.users.retrieve_user_customer_person import (
    RetrieveUserCustomerPerson,
)
from app.infrastructure.api.dependency.customer.person import (
    get_add_customer_person,
    get_change_customer_person,
    get_retrieve_customer_person,
)
from app.infrastructure.database.session import get_db
from app.infrastructure.repositories.user.user_customer import (
    AlchemyUserCustomerRepository,
)


def get_retrieve_user_customer_person(
    db: Session = Depends(get_db),
    retrieve_customer_person: RetrieveCustomerPerson = Depends(
        get_retrieve_customer_person
    ),
) -> RetrieveUserCustomerPerson:
    return RetrieveUserCustomerPerson(
        AlchemyUserCustomerRepository(db),
        retrieve_customer_person,
    )


def get_add_user_customer_person(
    db: Session = Depends(get_db),
    add_customer_person: AddCustomerPerson = Depends(get_add_customer_person),
) -> AddUserCustomerPerson:
    return AddUserCustomerPerson(
        AlchemyUserCustomerRepository(db),
        add_customer_person,
    )


def get_change_user_customer_person(
    db: Session = Depends(get_db),
    change_customer_person: ChangeCustomerPerson = Depends(
        get_change_customer_person
    ),
) -> ChangeUserCustomerPerson:
    return ChangeUserCustomerPerson(
        AlchemyUserCustomerRepository(db),
        change_customer_person,
    )
