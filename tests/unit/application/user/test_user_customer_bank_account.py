from dataclasses import replace

import pytest
from sqlalchemy.orm import Session

from app.application.dto.bank.bank_account import BankAccountIn
from app.application.dto.customer.customer_bank_account import (
    CustomerBankAccountIn,
)
from app.application.dto.user.user_customer import UserCustomerIn
from app.application.dto.user.user_customer_bank_account import (
    UserCustomerBankAccountIn,
)
from app.application.use_cases.customers.add_customer_bank_account import (
    AddCustomerBankAccount,
)
from app.application.use_cases.customers.change_customer_bank_account import (
    ChangeCustomerBankAccount,
)
from app.application.use_cases.customers.create_customer import CreateCustomer
from app.application.use_cases.customers.retrieve_customer import (
    RetrieveCustomer,
)
from app.application.use_cases.customers.retrieve_customer_bank_account import (
    RetrieveCustomerBankAccount,
)
from app.application.use_cases.users.add_user_customer_bank_account import (
    AddUserCustomerBankAccount,
)
from app.application.use_cases.users.change_user_customer_bank_account import (
    ChangeUserCustomerBankAccount,
)
from app.application.use_cases.users.create_user_customer import (
    CreateUserCustomer,
)
from app.application.use_cases.users.retrieve_user_customer_bank_account import (
    RetrieveUserCustomerBankAccount,
)
from app.infrastructure.repositories.bank.bank import AlchemyBankRepository
from app.infrastructure.repositories.customer.customer import (
    AlchemyCustomerRepository,
)
from app.infrastructure.repositories.user.user_customer import (
    AlchemyUserCustomerRepository,
)

pytestmark = pytest.mark.usefixtures("authorized")


@pytest.fixture
def bank_account_in(db: Session) -> BankAccountIn:
    """Account of Česká spořitelna, a seeded bank."""
    return BankAccountIn(
        bank_id=AlchemyBankRepository(db).get_by_code("0800").id,
        owner_name="Jan Novák",
        account_prefix="000019",
        account_number="2000145399",
        iban="CZ6508000000192000145399",
    )


@pytest.fixture
def add_user_customer_bank_account(
    db: Session,
    add_customer_bank_account: AddCustomerBankAccount,
) -> AddUserCustomerBankAccount:
    return AddUserCustomerBankAccount(
        AlchemyUserCustomerRepository(db),
        add_customer_bank_account,
    )


@pytest.fixture
def change_user_customer_bank_account(
    db: Session,
    change_customer_bank_account: ChangeCustomerBankAccount,
) -> ChangeUserCustomerBankAccount:
    return ChangeUserCustomerBankAccount(
        AlchemyUserCustomerRepository(db),
        change_customer_bank_account,
    )


@pytest.fixture
def retrieve_user_customer_bank_account(
    db: Session,
    retrieve_customer_bank_account: RetrieveCustomerBankAccount,
) -> RetrieveUserCustomerBankAccount:
    return RetrieveUserCustomerBankAccount(
        AlchemyUserCustomerRepository(db),
        retrieve_customer_bank_account,
    )


def test_add_user_customer_bank_account(
    add_user_customer_bank_account: AddUserCustomerBankAccount,
    bank_account_in: BankAccountIn,
    signed_in_user_id: int,
    db: Session,
):
    customer_repository = AlchemyCustomerRepository(db)
    customer = CreateUserCustomer(
        AlchemyUserCustomerRepository(db),
        CreateCustomer(
            customer_repository,
            RetrieveCustomer(customer_repository),
        ),
    ).execute(signed_in_user_id)

    added_bank_account = add_user_customer_bank_account.execute(
        UserCustomerBankAccountIn(
            signed_in_user_id,
            CustomerBankAccountIn(customer.id, bank_account_in),
        )
    )

    assert added_bank_account.owner_name == "Jan Novák"
    assert added_bank_account.bank.id == bank_account_in.bank_id


def test_change_user_customer_bank_account(
    add_user_customer_bank_account: AddUserCustomerBankAccount,
    change_user_customer_bank_account: ChangeUserCustomerBankAccount,
    bank_account_in: BankAccountIn,
    signed_in_user_id: int,
    db: Session,
):
    customer_repository = AlchemyCustomerRepository(db)
    customer = CreateUserCustomer(
        AlchemyUserCustomerRepository(db),
        CreateCustomer(
            customer_repository,
            RetrieveCustomer(customer_repository),
        ),
    ).execute(signed_in_user_id)
    added_bank_account = add_user_customer_bank_account.execute(
        UserCustomerBankAccountIn(
            signed_in_user_id,
            CustomerBankAccountIn(customer.id, bank_account_in),
        )
    )

    changed_bank_account = change_user_customer_bank_account.execute(
        UserCustomerBankAccountIn(
            signed_in_user_id,
            CustomerBankAccountIn(
                customer.id,
                replace(bank_account_in, owner_name="Petr Novák"),
            ),
        )
    )

    assert changed_bank_account == replace(
        added_bank_account,
        owner_name="Petr Novák",
    )


def test_retrieve_user_customer_bank_account(
    add_user_customer_bank_account: AddUserCustomerBankAccount,
    retrieve_user_customer_bank_account: RetrieveUserCustomerBankAccount,
    bank_account_in: BankAccountIn,
    signed_in_user_id: int,
    db: Session,
):
    customer_repository = AlchemyCustomerRepository(db)
    customer = CreateUserCustomer(
        AlchemyUserCustomerRepository(db),
        CreateCustomer(
            customer_repository,
            RetrieveCustomer(customer_repository),
        ),
    ).execute(signed_in_user_id)
    added_bank_account = add_user_customer_bank_account.execute(
        UserCustomerBankAccountIn(
            signed_in_user_id,
            CustomerBankAccountIn(customer.id, bank_account_in),
        )
    )

    retrieved_bank_account = retrieve_user_customer_bank_account.execute(
        UserCustomerIn(signed_in_user_id, customer.id)
    )

    assert retrieved_bank_account == added_bank_account
