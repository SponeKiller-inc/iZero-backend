from fastapi import Depends
from sqlalchemy.orm import Session

from app.application.use_cases.customers.add_customer_person import (
    AddCustomerPerson,
)
from app.application.use_cases.customers.change_customer_person import (
    ChangeCustomerPerson,
)
from app.application.use_cases.customers.retrieve_customer import (
    RetrieveCustomer,
)
from app.application.use_cases.customers.retrieve_customer_person import (
    RetrieveCustomerPerson,
)
from app.application.use_cases.persons.add_company import AddCompany
from app.application.use_cases.persons.add_entrepreneur import AddEntrepreneur
from app.application.use_cases.persons.add_natural_person import (
    AddNaturalPerson,
)
from app.application.use_cases.persons.change_company import ChangeCompany
from app.application.use_cases.persons.change_entrepreneur import (
    ChangeEntrepreneur,
)
from app.application.use_cases.persons.change_natural_person import (
    ChangeNaturalPerson,
)
from app.application.use_cases.persons.retrieve_person import RetrievePerson
from app.infrastructure.api.dependency.customer.customer import (
    get_retrieve_customer,
)
from app.infrastructure.api.dependency.user.person import (
    get_add_company,
    get_add_entrepreneur,
    get_add_natural_person,
    get_change_company,
    get_change_entrepreneur,
    get_change_natural_person,
    get_retrieve_person,
)
from app.infrastructure.database.session import get_db
from app.infrastructure.repositories.customer.customer_person import (
    AlchemyCustomerPersonRepository,
)


def get_retrieve_customer_person(
    db: Session = Depends(get_db),
    retrieve_customer: RetrieveCustomer = Depends(get_retrieve_customer),
    retrieve_person: RetrievePerson = Depends(get_retrieve_person),
) -> RetrieveCustomerPerson:
    return RetrieveCustomerPerson(
        AlchemyCustomerPersonRepository(db),
        retrieve_customer,
        retrieve_person,
    )


def get_add_customer_person(
    db: Session = Depends(get_db),
    retrieve_customer: RetrieveCustomer = Depends(get_retrieve_customer),
    add_natural_person: AddNaturalPerson = Depends(get_add_natural_person),
    add_entrepreneur: AddEntrepreneur = Depends(get_add_entrepreneur),
    add_company: AddCompany = Depends(get_add_company),
) -> AddCustomerPerson:
    return AddCustomerPerson(
        AlchemyCustomerPersonRepository(db),
        retrieve_customer,
        add_natural_person,
        add_entrepreneur,
        add_company,
    )


def get_change_customer_person(
    db: Session = Depends(get_db),
    retrieve_customer: RetrieveCustomer = Depends(get_retrieve_customer),
    change_natural_person: ChangeNaturalPerson = Depends(
        get_change_natural_person
    ),
    change_entrepreneur: ChangeEntrepreneur = Depends(get_change_entrepreneur),
    change_company: ChangeCompany = Depends(get_change_company),
) -> ChangeCustomerPerson:
    return ChangeCustomerPerson(
        AlchemyCustomerPersonRepository(db),
        retrieve_customer,
        change_natural_person,
        change_entrepreneur,
        change_company,
    )
