import pytest
from sqlalchemy.orm import Session

from app.application.use_cases.banks.add_bank_account import AddBankAccount
from app.application.use_cases.banks.change_bank_account import (
    ChangeBankAccount,
)
from app.application.use_cases.banks.retrieve_bank_account import (
    RetrieveBankAccount,
)
from app.application.use_cases.customers.add_customer_bank_account import (
    AddCustomerBankAccount,
)
from app.application.use_cases.customers.add_customer_person import (
    AddCustomerPerson,
)
from app.application.use_cases.customers.change_customer_bank_account import (
    ChangeCustomerBankAccount,
)
from app.application.use_cases.customers.change_customer_person import (
    ChangeCustomerPerson,
)
from app.application.use_cases.customers.retrieve_customer import (
    RetrieveCustomer,
)
from app.application.use_cases.customers.retrieve_customer_bank_account import (
    RetrieveCustomerBankAccount,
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
from app.infrastructure.repositories.bank.bank import AlchemyBankRepository
from app.infrastructure.repositories.bank.bank_account import (
    AlchemyBankAccountRepository,
)
from app.infrastructure.repositories.customer.customer import (
    AlchemyCustomerRepository,
)
from app.infrastructure.repositories.customer.customer_bank_account import (
    AlchemyCustomerBankAccountRepository,
)
from app.infrastructure.repositories.customer.customer_person import (
    AlchemyCustomerPersonRepository,
)


@pytest.fixture
def add_customer_bank_account(db: Session) -> AddCustomerBankAccount:
    return AddCustomerBankAccount(
        AlchemyCustomerBankAccountRepository(db),
        RetrieveCustomer(AlchemyCustomerRepository(db)),
        AddBankAccount(
            AlchemyBankRepository(db),
            AlchemyBankAccountRepository(db),
            RetrieveBankAccount(
                AlchemyBankRepository(db),
                AlchemyBankAccountRepository(db),
            ),
        ),
    )


@pytest.fixture
def change_customer_bank_account(db: Session) -> ChangeCustomerBankAccount:
    return ChangeCustomerBankAccount(
        AlchemyCustomerBankAccountRepository(db),
        RetrieveCustomer(AlchemyCustomerRepository(db)),
        ChangeBankAccount(
            AlchemyBankRepository(db),
            AlchemyBankAccountRepository(db),
            RetrieveBankAccount(
                AlchemyBankRepository(db),
                AlchemyBankAccountRepository(db),
            ),
        ),
    )


@pytest.fixture
def retrieve_customer_bank_account(db: Session) -> RetrieveCustomerBankAccount:
    return RetrieveCustomerBankAccount(
        AlchemyCustomerBankAccountRepository(db),
        RetrieveCustomer(AlchemyCustomerRepository(db)),
        RetrieveBankAccount(
            AlchemyBankRepository(db),
            AlchemyBankAccountRepository(db),
        ),
    )


@pytest.fixture
def add_customer_person(
    db: Session,
    add_natural_person: AddNaturalPerson,
    add_entrepreneur: AddEntrepreneur,
    add_company: AddCompany,
) -> AddCustomerPerson:
    return AddCustomerPerson(
        AlchemyCustomerPersonRepository(db),
        RetrieveCustomer(AlchemyCustomerRepository(db)),
        add_natural_person,
        add_entrepreneur,
        add_company,
    )


@pytest.fixture
def change_customer_person(
    db: Session,
    change_natural_person: ChangeNaturalPerson,
    change_entrepreneur: ChangeEntrepreneur,
    change_company: ChangeCompany,
) -> ChangeCustomerPerson:
    return ChangeCustomerPerson(
        AlchemyCustomerPersonRepository(db),
        RetrieveCustomer(AlchemyCustomerRepository(db)),
        change_natural_person,
        change_entrepreneur,
        change_company,
    )


@pytest.fixture
def retrieve_customer_person(
    db: Session,
    retrieve_person: RetrievePerson,
) -> RetrieveCustomerPerson:
    return RetrieveCustomerPerson(
        AlchemyCustomerPersonRepository(db),
        RetrieveCustomer(AlchemyCustomerRepository(db)),
        retrieve_person,
    )
