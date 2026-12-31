from dataclasses import dataclass


@dataclass(frozen=True)
class CurrencyOut:
    """DTO carrying a currency of the currency catalogue."""
    id: int
    code: str
