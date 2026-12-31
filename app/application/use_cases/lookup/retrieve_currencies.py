from app.application.constants.use_case import UseCase
from app.application.dto.invoice.currency import CurrencyOut
from app.application.security.authorize import authorize
from app.domain.invoices.repositories.currency import CurrencyRepository
from app.domain.shared.constants.entity_type import EntityType


class RetrieveCurrencies:

    def __init__(self, currency_repository: CurrencyRepository) -> None:
        """
        Initialize use-case

        Args:
            currency_repository: Currency repository
        """
        self.currency_repository = currency_repository

    @authorize(EntityType.INVOICES, UseCase.INVOICES_RETRIEVE_CURRENCIES)
    def execute(self) -> list[CurrencyOut]:
        """
        Retrieve all currencies of the catalogue

        Returns:
            List of all currencies, empty if the catalogue is empty
        """
        return [
            CurrencyOut(id=currency.id, code=currency.code.value)
            for currency in self.currency_repository.get_all()
        ]
