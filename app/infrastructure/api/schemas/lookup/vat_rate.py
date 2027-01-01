from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class VatRateSchemaOut(BaseModel):
    """Schema carrying a VAT rate of the VAT rate catalogue."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    rate: Decimal
