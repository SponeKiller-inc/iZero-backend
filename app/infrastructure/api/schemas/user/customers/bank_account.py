from app.infrastructure.api.schemas.bank.bank_account import (
    BankAccountSchemaIn,
    BankAccountSchemaOut,
)


class UserCustomerBankAccountSchemaIn(BankAccountSchemaIn):
    """Schema carrying the customer's bank account to add or change."""


class UserCustomerBankAccountSchemaOut(BankAccountSchemaOut):
    """Schema carrying the customer's bank account."""
