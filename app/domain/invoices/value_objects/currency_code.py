from dataclasses import dataclass
from typing import ClassVar

from app.domain.shared.value_objects.base import BaseValueObject


@dataclass(frozen=True)
class CurrencyCode(BaseValueObject):
    """ISO 4217 alphabetic currency code, e.g. CZK."""
    length: ClassVar[int] = 3
    pattern: ClassVar[str] = r"^[A-Z]{3}$"
