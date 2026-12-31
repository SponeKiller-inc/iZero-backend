from app.application.seed_data.currencies import CURRENCIES
from app.domain.invoices.entities.currency import Currency
from app.domain.invoices.repositories.currency import CurrencyRepository
from app.domain.invoices.value_objects.currency_code import CurrencyCode


class SeedDefaultCurrencies:
    """Ensures the currency catalogue is created"""

    def __init__(self, currency_repository: CurrencyRepository) -> None:
        self.currency_repository = currency_repository

    def execute(self) -> None:
        """
        Inserts missing currencies; existing ones are never changed, as issued
        invoices refer to them.
        """
        for code in CURRENCIES:
            if self.currency_repository.get_by_code(code) is None:
                self.currency_repository.save(
                    Currency.create(CurrencyCode(code))
                )
