from app.domain.invoices.entities.invoice_supplier import InvoiceSupplier
from app.domain.invoices.value_objects.party_address import PartyAddress
from app.infrastructure.models.invoice.invoice_suppliers import (
    InvoiceSupplierModel,
)
from app.infrastructure.repositories.base import BaseAlchemyRepository


class AlchemyInvoiceSupplierRepository(BaseAlchemyRepository):
    def get(self, invoice_id: int) -> InvoiceSupplier | None:
        """
        Get the supplier of the invoice

        Args:
            invoice_id: ID of the invoice

        Returns:
            InvoiceSupplier entity if found, else None
        """

        invoice_supplier_model = (
            self.db
                .query(InvoiceSupplierModel)
                .filter(InvoiceSupplierModel.invoice_id == invoice_id)
                .first()
        )

        if invoice_supplier_model is None:
            return None

        return self._to_entity(invoice_supplier_model)

    def save(self, invoice_supplier: InvoiceSupplier) -> InvoiceSupplier:
        """
        Save new invoice supplier; stored ones cannot be changed, so
        existing ones are returned unchanged

        Args:
            invoice_supplier: InvoiceSupplier entity to save

        Returns:
            Saved InvoiceSupplier entity
        """

        if invoice_supplier.id is None:
            return self._insert(invoice_supplier)

        return invoice_supplier

    def _insert(self, invoice_supplier: InvoiceSupplier) -> InvoiceSupplier:
        invoice_supplier_model = InvoiceSupplierModel(
            invoice_id=invoice_supplier.invoice_id,
            name=invoice_supplier.name,
            registration_number=invoice_supplier.registration_number,
            vat_number=invoice_supplier.vat_number,
            street=invoice_supplier.address.street,
            city=invoice_supplier.address.city,
            postal_code=invoice_supplier.address.postal_code,
            country=invoice_supplier.address.country,
        )
        self.db.add(invoice_supplier_model)
        self.db.flush()
        self.db.refresh(invoice_supplier_model)

        return self._to_entity(invoice_supplier_model)

    @staticmethod
    def _to_entity(
        invoice_supplier_model: InvoiceSupplierModel,
    ) -> InvoiceSupplier:
        return InvoiceSupplier(
            id=invoice_supplier_model.id,
            invoice_id=invoice_supplier_model.invoice_id,
            name=invoice_supplier_model.name,
            registration_number=invoice_supplier_model.registration_number,
            vat_number=invoice_supplier_model.vat_number,
            address=PartyAddress(
                street=invoice_supplier_model.street,
                city=invoice_supplier_model.city,
                postal_code=invoice_supplier_model.postal_code,
                country=invoice_supplier_model.country,
            ),
        )
