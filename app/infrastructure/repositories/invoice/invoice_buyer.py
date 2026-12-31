from app.domain.invoices.entities.invoice_buyer import InvoiceBuyer
from app.domain.invoices.value_objects.party_address import PartyAddress
from app.infrastructure.models.invoice.invoice_buyers import (
    InvoiceBuyerModel,
)
from app.infrastructure.repositories.base import BaseAlchemyRepository


class AlchemyInvoiceBuyerRepository(BaseAlchemyRepository):
    def get(self, invoice_id: int) -> InvoiceBuyer | None:
        """
        Get the buyer of the invoice

        Args:
            invoice_id: ID of the invoice

        Returns:
            InvoiceBuyer entity if found, else None
        """

        invoice_buyer_model = (
            self.db
                .query(InvoiceBuyerModel)
                .filter(InvoiceBuyerModel.invoice_id == invoice_id)
                .first()
        )

        if invoice_buyer_model is None:
            return None

        return self._to_entity(invoice_buyer_model)

    def save(self, invoice_buyer: InvoiceBuyer) -> InvoiceBuyer:
        """
        Save new invoice buyer; stored ones cannot be changed, so
        existing ones are returned unchanged

        Args:
            invoice_buyer: InvoiceBuyer entity to save

        Returns:
            Saved InvoiceBuyer entity
        """

        if invoice_buyer.id is None:
            return self._insert(invoice_buyer)

        return invoice_buyer

    def _insert(self, invoice_buyer: InvoiceBuyer) -> InvoiceBuyer:
        invoice_buyer_model = InvoiceBuyerModel(
            invoice_id=invoice_buyer.invoice_id,
            name=invoice_buyer.name,
            registration_number=invoice_buyer.registration_number,
            vat_number=invoice_buyer.vat_number,
            street=invoice_buyer.address.street,
            city=invoice_buyer.address.city,
            postal_code=invoice_buyer.address.postal_code,
            country=invoice_buyer.address.country,
        )
        self.db.add(invoice_buyer_model)
        self.db.flush()
        self.db.refresh(invoice_buyer_model)

        return self._to_entity(invoice_buyer_model)

    @staticmethod
    def _to_entity(
        invoice_buyer_model: InvoiceBuyerModel,
    ) -> InvoiceBuyer:
        return InvoiceBuyer(
            id=invoice_buyer_model.id,
            invoice_id=invoice_buyer_model.invoice_id,
            name=invoice_buyer_model.name,
            registration_number=invoice_buyer_model.registration_number,
            vat_number=invoice_buyer_model.vat_number,
            address=PartyAddress(
                street=invoice_buyer_model.street,
                city=invoice_buyer_model.city,
                postal_code=invoice_buyer_model.postal_code,
                country=invoice_buyer_model.country,
            ),
        )
