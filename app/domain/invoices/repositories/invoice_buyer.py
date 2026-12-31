from typing import Protocol

from app.domain.invoices.entities.invoice_buyer import InvoiceBuyer


class InvoiceBuyerRepository(Protocol):
    def get(self, invoice_id: int) -> InvoiceBuyer | None:
        """
        Get the buyer of the invoice

        Args:
            invoice_id: ID of the invoice

        Returns:
            InvoiceBuyer entity if found, else None
        """
        ...

    def save(self, invoice_buyer: InvoiceBuyer) -> InvoiceBuyer:
        """
        Save new invoice buyer; stored ones cannot be changed, so
        existing ones are returned unchanged

        Args:
            invoice_buyer: InvoiceBuyer entity to save

        Returns:
            Saved InvoiceBuyer entity
        """
        ...
