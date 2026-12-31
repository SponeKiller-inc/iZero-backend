from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class VatRateOut:
    """DTO carrying a VAT rate of the VAT rate catalogue."""
    id: int
    rate: Decimal
