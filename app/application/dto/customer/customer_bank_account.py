from dataclasses import dataclass

from app.application.dto.bank.bank_account import BankAccountIn


@dataclass(frozen=True)
class CustomerBankAccountIn:
    """
    Input DTO for AddCustomerBankAccount and ChangeCustomerBankAccount
    use-cases.
    """
    customer_id: int
    bank_account: BankAccountIn
