from decimal import Decimal
from typing import Protocol

from app.domain.invoices.entities.vat_rate import VatRate


class VatRateRepository(Protocol):
    def get(self, vat_rate_id: int) -> VatRate | None:
        """
        Get VAT rate by ID

        Args:
            vat_rate_id: VAT rate ID

        Returns:
            VatRate entity if found, else None
        """
        ...

    def get_by_rate(self, rate: Decimal) -> VatRate | None:
        """
        Get VAT rate by its rate

        Args:
            rate: Rate in percent

        Returns:
            VatRate entity if found, else None
        """
        ...

    def get_all(self) -> list[VatRate]:
        """
        Get all VAT rates of the catalogue, highest rate first

        Returns:
            List of VatRate entities
        """
        ...

    def save(self, vat_rate: VatRate) -> VatRate:
        """
        Save new VAT rate; used by the seed only, the catalogue is read-only
        for the application

        Args:
            vat_rate: VatRate entity to save

        Returns:
            Saved VAT rate entity
        """
        ...
