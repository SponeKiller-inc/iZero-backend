from typing import Protocol

from app.domain.invoices.entities.currency import Currency


class CurrencyRepository(Protocol):
    def get(self, currency_id: int) -> Currency | None:
        """
        Get currency by ID

        Args:
            currency_id: Currency ID

        Returns:
            Currency entity if found, else None
        """
        ...

    def get_by_code(self, code: str) -> Currency | None:
        """
        Get currency by its ISO 4217 code

        Args:
            code: ISO 4217 currency code

        Returns:
            Currency entity if found, else None
        """
        ...

    def get_all(self) -> list[Currency]:
        """
        Get all currencies of the catalogue, ordered by code

        Returns:
            List of Currency entities
        """
        ...

    def save(self, currency: Currency) -> Currency:
        """
        Save new currency; used by the seed only, the catalogue is read-only
        for the application

        Args:
            currency: Currency entity to save

        Returns:
            Saved currency entity
        """
        ...
