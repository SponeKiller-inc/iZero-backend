from dataclasses import dataclass


@dataclass(frozen=True)
class CustomerOut:
    """DTO carrying a customer."""
    id: int
    is_active: bool
