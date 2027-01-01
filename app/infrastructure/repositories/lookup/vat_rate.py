from decimal import Decimal

from app.domain.invoices.entities.vat_rate import VatRate
from app.infrastructure.models.lookup.vat_rates import VatRateModel
from app.infrastructure.repositories.base import BaseAlchemyRepository


class AlchemyVatRateRepository(BaseAlchemyRepository):
    def get(self, vat_rate_id: int) -> VatRate | None:
        """
        Get VAT rate by ID

        Args:
            vat_rate_id: VAT rate ID

        Returns:
            VatRate entity if found, else None
        """

        vat_rate_model = (
            self.db
                .query(VatRateModel)
                .filter(VatRateModel.id == vat_rate_id)
                .first()
        )

        if vat_rate_model is None:
            return None

        return self._to_entity(vat_rate_model)

    def get_by_rate(self, rate: Decimal) -> VatRate | None:
        """
        Get VAT rate by its rate

        Args:
            rate: Rate in percent

        Returns:
            VatRate entity if found, else None
        """

        vat_rate_model = (
            self.db
                .query(VatRateModel)
                .filter(VatRateModel.rate == rate)
                .first()
        )

        if vat_rate_model is None:
            return None

        return self._to_entity(vat_rate_model)

    def get_all(self) -> list[VatRate]:
        """
        Get all VAT rates of the catalogue, highest rate first

        Returns:
            List of VatRate entities
        """

        return [
            self._to_entity(vat_rate_model)
            for vat_rate_model in (
                self.db
                    .query(VatRateModel)
                    .order_by(VatRateModel.rate.desc())
                    .all()
            )
        ]

    def save(self, vat_rate: VatRate) -> VatRate:
        """
        Save new VAT rate; the catalogue is read-only, so an existing one is
        returned unchanged

        Args:
            vat_rate: VatRate entity to save

        Returns:
            Saved VAT rate entity
        """

        if vat_rate.id is None:
            return self._insert(vat_rate)

        return vat_rate

    def _insert(self, vat_rate: VatRate) -> VatRate:
        vat_rate_model = VatRateModel(rate=vat_rate.rate)
        self.db.add(vat_rate_model)
        self.db.flush()
        self.db.refresh(vat_rate_model)

        return self._to_entity(vat_rate_model)

    @staticmethod
    def _to_entity(vat_rate_model: VatRateModel) -> VatRate:
        return VatRate(id=vat_rate_model.id, rate=vat_rate_model.rate)
