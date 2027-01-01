from pydantic import BaseModel, ConfigDict


class CurrencySchemaOut(BaseModel):
    """Schema carrying a currency of the currency catalogue."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    code: str
