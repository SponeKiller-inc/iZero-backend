from fastapi import Depends
from sqlalchemy.orm import Session

from app.application.use_cases.customers.add_customer_bank_account import (
    AddCustomerBankAccount,
)
from app.application.use_cases.customers.change_customer_bank_account import (
    ChangeCustomerBankAccount,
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
from app.application.use_cases.users.retrieve_user_customer_bank_account import (
    RetrieveUserCustomerBankAccount,
)
from app.infrastructure.api.dependency.customer.bank_account import (
    get_add_customer_bank_account,
    get_change_customer_bank_account,
    get_retrieve_customer_bank_account,
)
from app.infrastructure.database.session import get_db
from app.infrastructure.repositories.user.user_customer import (
    AlchemyUserCustomerRepository,
)


def get_retrieve_user_customer_bank_account(
    db: Session = Depends(get_db),
    retrieve_customer_bank_account: RetrieveCustomerBankAccount = Depends(
        get_retrieve_customer_bank_account
    ),
) -> RetrieveUserCustomerBankAccount:
    return RetrieveUserCustomerBankAccount(
        AlchemyUserCustomerRepository(db),
        retrieve_customer_bank_account,
    )


def get_add_user_customer_bank_account(
    db: Session = Depends(get_db),
    add_customer_bank_account: AddCustomerBankAccount = Depends(
        get_add_customer_bank_account
    ),
) -> AddUserCustomerBankAccount:
    return AddUserCustomerBankAccount(
        AlchemyUserCustomerRepository(db),
        add_customer_bank_account,
    )


def get_change_user_customer_bank_account(
    db: Session = Depends(get_db),
    change_customer_bank_account: ChangeCustomerBankAccount = Depends(
        get_change_customer_bank_account
    ),
) -> ChangeUserCustomerBankAccount:
    return ChangeUserCustomerBankAccount(
        AlchemyUserCustomerRepository(db),
        change_customer_bank_account,
    )
