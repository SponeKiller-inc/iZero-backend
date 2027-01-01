from typing import Protocol

from app.domain.invoices.entities.invoice_supplier import InvoiceSupplier


class InvoiceSupplierRepository(Protocol):
    def get(self, invoice_id: int) -> InvoiceSupplier | None:
        """
        Get the supplier of the invoice

        Args:
            invoice_id: ID of the invoice

        Returns:
            InvoiceSupplier entity if found, else None
        """
        ...

    def save(self, invoice_supplier: InvoiceSupplier) -> InvoiceSupplier:
        """
        Save new invoice supplier; stored ones cannot be changed, so
        existing ones are returned unchanged

        Args:
            invoice_supplier: InvoiceSupplier entity to save

        Returns:
            Saved InvoiceSupplier entity
        """
        ...
