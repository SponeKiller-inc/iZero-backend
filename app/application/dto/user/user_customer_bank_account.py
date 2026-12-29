from dataclasses import dataclass

from app.application.dto.customer.customer_bank_account import (
    CustomerBankAccountIn,
)


@dataclass(frozen=True)
class UserCustomerBankAccountIn:
    """
    Input DTO for AddUserCustomerBankAccount and ChangeUserCustomerBankAccount
    use-cases.
    """
    user_id: int
    customer_bank_account: CustomerBankAccountIn
