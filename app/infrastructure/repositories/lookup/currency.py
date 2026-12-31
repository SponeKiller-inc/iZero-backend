from app.domain.invoices.entities.currency import Currency
from app.domain.invoices.value_objects.currency_code import CurrencyCode
from app.infrastructure.models.lookup.currencies import CurrencyModel
from app.infrastructure.repositories.base import BaseAlchemyRepository


class AlchemyCurrencyRepository(BaseAlchemyRepository):
    def get(self, currency_id: int) -> Currency | None:
        """
        Get currency by ID

        Args:
            currency_id: Currency ID

        Returns:
            Currency entity if found, else None
        """

        currency_model = (
            self.db
                .query(CurrencyModel)
                .filter(CurrencyModel.id == currency_id)
                .first()
        )

        if currency_model is None:
            return None

        return self._to_entity(currency_model)

    def get_by_code(self, code: str) -> Currency | None:
        """
        Get currency by its ISO 4217 code

        Args:
            code: ISO 4217 currency code

        Returns:
            Currency entity if found, else None
        """

        currency_model = (
            self.db
                .query(CurrencyModel)
                .filter(CurrencyModel.code == code)
                .first()
        )

        if currency_model is None:
            return None

        return self._to_entity(currency_model)

    def get_all(self) -> list[Currency]:
        """
        Get all currencies of the catalogue, ordered by code

        Returns:
            List of Currency entities
        """

        return [
            self._to_entity(currency_model)
            for currency_model in (
                self.db
                    .query(CurrencyModel)
                    .order_by(CurrencyModel.code)
                    .all()
            )
        ]

    def save(self, currency: Currency) -> Currency:
        """
        Save new currency; the catalogue is read-only, so an existing one is
        returned unchanged

        Args:
            currency: Currency entity to save

        Returns:
            Saved currency entity
        """

        if currency.id is None:
            return self._insert(currency)

        return currency

    def _insert(self, currency: Currency) -> Currency:
        currency_model = CurrencyModel(code=currency.code.value)
        self.db.add(currency_model)
        self.db.flush()
        self.db.refresh(currency_model)

        return self._to_entity(currency_model)

    @staticmethod
    def _to_entity(currency_model: CurrencyModel) -> Currency:
        return Currency(
            id=currency_model.id,
            code=CurrencyCode(currency_model.code),
        )
