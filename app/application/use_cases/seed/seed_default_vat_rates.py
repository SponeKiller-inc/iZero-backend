from decimal import Decimal

from app.application.seed_data.vat_rates import VAT_RATES
from app.domain.invoices.entities.vat_rate import VatRate
from app.domain.invoices.repositories.vat_rate import VatRateRepository


class SeedDefaultVatRates:
    """Ensures the VAT rate catalogue is created"""

    def __init__(self, vat_rate_repository: VatRateRepository) -> None:
        self.vat_rate_repository = vat_rate_repository

    def execute(self) -> None:
        """
        Inserts missing VAT rates; existing ones are never changed, as issued
        invoices refer to them.
        """
        for value in VAT_RATES:
            rate = Decimal(value)

            if self.vat_rate_repository.get_by_rate(rate) is None:
                self.vat_rate_repository.save(VatRate.create(rate))
