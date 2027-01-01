from app.application.constants.use_case import UseCase
from app.application.dto.invoice.vat_rate import VatRateOut
from app.application.security.authorize import authorize
from app.domain.invoices.repositories.vat_rate import VatRateRepository
from app.domain.shared.constants.entity_type import EntityType


class RetrieveVatRates:

    def __init__(self, vat_rate_repository: VatRateRepository) -> None:
        """
        Initialize use-case

        Args:
            vat_rate_repository: VAT rate repository
        """
        self.vat_rate_repository = vat_rate_repository

    @authorize(EntityType.INVOICES, UseCase.INVOICES_RETRIEVE_VAT_RATES)
    def execute(self) -> list[VatRateOut]:
        """
        Retrieve all VAT rates of the catalogue

        Returns:
            List of all VAT rates, empty if the catalogue is empty
        """
        return [
            VatRateOut(id=vat_rate.id, rate=vat_rate.rate)
            for vat_rate in self.vat_rate_repository.get_all()
        ]
