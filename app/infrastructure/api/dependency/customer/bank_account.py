from fastapi import Depends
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
from app.application.use_cases.customers.change_customer_bank_account import (
    ChangeCustomerBankAccount,
)
from app.application.use_cases.customers.retrieve_customer import (
    RetrieveCustomer,
)
from app.application.use_cases.customers.retrieve_customer_bank_account import (
    RetrieveCustomerBankAccount,
)
from app.infrastructure.api.dependency.customer.customer import (
    get_retrieve_customer,
)
from app.infrastructure.database.session import get_db
from app.infrastructure.repositories.bank.bank import AlchemyBankRepository
from app.infrastructure.repositories.bank.bank_account import (
    AlchemyBankAccountRepository,
)
from app.infrastructure.repositories.customer.customer_bank_account import (
    AlchemyCustomerBankAccountRepository,
)


def get_retrieve_bank_account(
    db: Session = Depends(get_db),
) -> RetrieveBankAccount:
    return RetrieveBankAccount(
        AlchemyBankRepository(db),
        AlchemyBankAccountRepository(db),
    )


def get_retrieve_customer_bank_account(
    db: Session = Depends(get_db),
    retrieve_customer: RetrieveCustomer = Depends(get_retrieve_customer),
    retrieve_bank_account: RetrieveBankAccount = Depends(
        get_retrieve_bank_account
    ),
) -> RetrieveCustomerBankAccount:
    return RetrieveCustomerBankAccount(
        AlchemyCustomerBankAccountRepository(db),
        retrieve_customer,
        retrieve_bank_account,
    )


def get_add_customer_bank_account(
    db: Session = Depends(get_db),
    retrieve_customer: RetrieveCustomer = Depends(get_retrieve_customer),
    retrieve_bank_account: RetrieveBankAccount = Depends(
        get_retrieve_bank_account
    ),
) -> AddCustomerBankAccount:
    return AddCustomerBankAccount(
        AlchemyCustomerBankAccountRepository(db),
        retrieve_customer,
        AddBankAccount(
            AlchemyBankRepository(db),
            AlchemyBankAccountRepository(db),
            retrieve_bank_account,
        ),
    )


def get_change_customer_bank_account(
    db: Session = Depends(get_db),
    retrieve_customer: RetrieveCustomer = Depends(get_retrieve_customer),
    retrieve_bank_account: RetrieveBankAccount = Depends(
        get_retrieve_bank_account
    ),
) -> ChangeCustomerBankAccount:
    return ChangeCustomerBankAccount(
        AlchemyCustomerBankAccountRepository(db),
        retrieve_customer,
        ChangeBankAccount(
            AlchemyBankRepository(db),
            AlchemyBankAccountRepository(db),
            retrieve_bank_account,
        ),
    )
