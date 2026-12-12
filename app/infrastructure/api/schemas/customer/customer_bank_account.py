from pydantic import BaseModel, ConfigDict

from app.infrastructure.api.schemas.lookup.bank import BankSchemaOut


class CustomerBankAccountSchemaIn(BaseModel):
    """Schema carrying bank account data of a customer to add or change."""

    bank_id: int
    owner_name: str
    account_prefix: str = "000000"
    account_number: str
    iban: str


class CustomerBankAccountSchemaOut(BaseModel):
    """Schema carrying the customer's bank account together with its bank."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    owner_name: str
    account_prefix: str
    account_number: str
    iban: str
    bank: BankSchemaOut
