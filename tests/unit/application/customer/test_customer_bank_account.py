from dataclasses import replace

import pytest
from sqlalchemy.orm import Session

from app.application.dto.bank.bank_account import BankAccountIn
from app.application.dto.customer.customer_bank_account import (
    CustomerBankAccountIn,
)
from app.application.use_cases.customers.add_customer_bank_account import (
    AddCustomerBankAccount,
)
from app.application.use_cases.customers.change_customer_bank_account import (
    ChangeCustomerBankAccount,
)
from app.application.use_cases.customers.create_customer import (
    CreateCustomer,
)
from app.application.use_cases.customers.retrieve_customer import (
    RetrieveCustomer,
)
from app.application.use_cases.customers.retrieve_customer_bank_account import (
    RetrieveCustomerBankAccount,
)
from app.infrastructure.repositories.bank.bank import AlchemyBankRepository
from app.infrastructure.repositories.customer.customer import (
    AlchemyCustomerRepository,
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


def test_add_customer_bank_account(
    add_customer_bank_account: AddCustomerBankAccount,
    bank_account_in: BankAccountIn,
    db: Session,
):
    customer_repository = AlchemyCustomerRepository(db)
    customer = CreateCustomer(
        customer_repository,
        RetrieveCustomer(customer_repository),
    ).execute()

    added_bank_account = add_customer_bank_account.execute(
        CustomerBankAccountIn(customer.id, bank_account_in)
    )

    assert added_bank_account.owner_name == "Jan Novák"
    assert added_bank_account.iban == "CZ6508000000192000145399"
    assert added_bank_account.bank.id == bank_account_in.bank_id


def test_change_customer_bank_account(
    add_customer_bank_account: AddCustomerBankAccount,
    change_customer_bank_account: ChangeCustomerBankAccount,
    bank_account_in: BankAccountIn,
    db: Session,
):
    customer_repository = AlchemyCustomerRepository(db)
    customer = CreateCustomer(
        customer_repository,
        RetrieveCustomer(customer_repository),
    ).execute()
    added_bank_account = add_customer_bank_account.execute(
        CustomerBankAccountIn(customer.id, bank_account_in)
    )

    changed_bank_account = change_customer_bank_account.execute(
        CustomerBankAccountIn(
            customer.id,
            replace(bank_account_in, owner_name="Petr Novák"),
        )
    )

    assert changed_bank_account == replace(
        added_bank_account,
        owner_name="Petr Novák",
    )


def test_retrieve_customer_bank_account(
    add_customer_bank_account: AddCustomerBankAccount,
    retrieve_customer_bank_account: RetrieveCustomerBankAccount,
    bank_account_in: BankAccountIn,
    db: Session,
):
    customer_repository = AlchemyCustomerRepository(db)
    customer = CreateCustomer(
        customer_repository,
        RetrieveCustomer(customer_repository),
    ).execute()
    added_bank_account = add_customer_bank_account.execute(
        CustomerBankAccountIn(customer.id, bank_account_in)
    )

    retrieved_bank_account = retrieve_customer_bank_account.execute(
        customer.id
    )

    assert retrieved_bank_account == added_bank_account
