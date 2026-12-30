from app.infrastructure.api.schemas.bank.bank_account import (
    BankAccountSchemaIn,
    BankAccountSchemaOut,
)


class UserBankAccountSchemaIn(BankAccountSchemaIn):
    """Schema carrying the user's bank account to add or change."""


class UserBankAccountSchemaOut(BankAccountSchemaOut):
    """Schema carrying the user's bank account."""
