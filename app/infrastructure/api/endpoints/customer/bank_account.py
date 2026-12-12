from fastapi import APIRouter, Depends, status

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
from app.application.use_cases.customers.retrieve_customer_bank_account import (
    RetrieveCustomerBankAccount,
)
from app.infrastructure.api.dependency.customer.bank_account import (
    get_add_customer_bank_account,
    get_change_customer_bank_account,
    get_retrieve_customer_bank_account,
)
from app.infrastructure.api.schemas.base import ResponseContainer
from app.infrastructure.api.schemas.customer.customer_bank_account import (
    CustomerBankAccountSchemaIn,
    CustomerBankAccountSchemaOut,
)

router = APIRouter(tags=["customer-bank-account"])


@router.get(
    "/{customer_id}/bank-account",
    response_model=ResponseContainer[CustomerBankAccountSchemaOut],
    status_code=status.HTTP_200_OK,
)
async def get_customer_bank_account(
    customer_id: int,
    retrieve_customer_bank_account: RetrieveCustomerBankAccount = Depends(
        get_retrieve_customer_bank_account
    ),
):
    bank_account = retrieve_customer_bank_account.execute(customer_id)

    return ResponseContainer(data=bank_account)


@router.post(
    "/{customer_id}/bank-account",
    response_model=ResponseContainer[CustomerBankAccountSchemaOut],
    status_code=status.HTTP_201_CREATED,
)
async def add_customer_bank_account(
    customer_id: int,
    bank_account: CustomerBankAccountSchemaIn,
    add_customer_bank_account: AddCustomerBankAccount = Depends(
        get_add_customer_bank_account
    ),
):
    dto = CustomerBankAccountIn(
        customer_id=customer_id,
        bank_account=BankAccountIn(
            bank_id=bank_account.bank_id,
            owner_name=bank_account.owner_name,
            account_prefix=bank_account.account_prefix,
            account_number=bank_account.account_number,
            iban=bank_account.iban,
        ),
    )

    added = add_customer_bank_account.execute(dto)

    return ResponseContainer(data=added)


@router.put(
    "/{customer_id}/bank-account",
    response_model=ResponseContainer[CustomerBankAccountSchemaOut],
    status_code=status.HTTP_200_OK,
)
async def change_customer_bank_account(
    customer_id: int,
    bank_account: CustomerBankAccountSchemaIn,
    change_customer_bank_account: ChangeCustomerBankAccount = Depends(
        get_change_customer_bank_account
    ),
):
    dto = CustomerBankAccountIn(
        customer_id=customer_id,
        bank_account=BankAccountIn(
            bank_id=bank_account.bank_id,
            owner_name=bank_account.owner_name,
            account_prefix=bank_account.account_prefix,
            account_number=bank_account.account_number,
            iban=bank_account.iban,
        ),
    )

    changed = change_customer_bank_account.execute(dto)

    return ResponseContainer(data=changed)
