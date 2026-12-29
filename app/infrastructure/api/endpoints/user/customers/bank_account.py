from fastapi import APIRouter, Depends, status

from app.application.dto.bank.bank_account import BankAccountIn
from app.application.dto.customer.customer_bank_account import (
    CustomerBankAccountIn,
)
from app.application.dto.user.user_customer import UserCustomerIn
from app.application.dto.user.user_customer_bank_account import (
    UserCustomerBankAccountIn,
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
from app.infrastructure.api.dependency.user.customers.bank_account import (
    get_add_user_customer_bank_account,
    get_change_user_customer_bank_account,
    get_retrieve_user_customer_bank_account,
)
from app.infrastructure.api.schemas.base import ResponseContainer
from app.infrastructure.api.schemas.user.customers.bank_account import (
    UserCustomerBankAccountSchemaIn,
    UserCustomerBankAccountSchemaOut,
)

router = APIRouter(tags=["user-customer-bank-account"])


@router.get(
    "/customers/{customer_id}/bank-account",
    response_model=ResponseContainer[UserCustomerBankAccountSchemaOut],
    status_code=status.HTTP_200_OK,
)
async def get_user_customer_bank_account(
    user_id: int,
    customer_id: int,
    retrieve_bank_account: RetrieveUserCustomerBankAccount = Depends(
        get_retrieve_user_customer_bank_account
    ),
):
    bank_account = retrieve_bank_account.execute(
        UserCustomerIn(user_id=user_id, customer_id=customer_id)
    )

    return ResponseContainer(data=bank_account)


@router.post(
    "/customers/{customer_id}/bank-account",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def add_user_customer_bank_account(
    user_id: int,
    customer_id: int,
    bank_account: UserCustomerBankAccountSchemaIn,
    add_user_customer_bank_account: AddUserCustomerBankAccount = Depends(
        get_add_user_customer_bank_account
    ),
):
    dto = UserCustomerBankAccountIn(
        user_id=user_id,
        customer_bank_account=CustomerBankAccountIn(
            customer_id=customer_id,
            bank_account=BankAccountIn(
                bank_id=bank_account.bank_id,
                owner_name=bank_account.owner_name,
                account_prefix=bank_account.account_prefix,
                account_number=bank_account.account_number,
                iban=bank_account.iban,
            ),
        ),
    )

    add_user_customer_bank_account.execute(dto)


@router.put(
    "/customers/{customer_id}/bank-account",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def change_user_customer_bank_account(
    user_id: int,
    customer_id: int,
    bank_account: UserCustomerBankAccountSchemaIn,
    change_user_customer_bank_account: ChangeUserCustomerBankAccount = Depends(
        get_change_user_customer_bank_account
    ),
):
    dto = UserCustomerBankAccountIn(
        user_id=user_id,
        customer_bank_account=CustomerBankAccountIn(
            customer_id=customer_id,
            bank_account=BankAccountIn(
                bank_id=bank_account.bank_id,
                owner_name=bank_account.owner_name,
                account_prefix=bank_account.account_prefix,
                account_number=bank_account.account_number,
                iban=bank_account.iban,
            ),
        ),
    )

    change_user_customer_bank_account.execute(dto)
