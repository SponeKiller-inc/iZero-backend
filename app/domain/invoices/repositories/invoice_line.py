from typing import Protocol

from app.domain.invoices.entities.invoice_line import InvoiceLine


class InvoiceLineRepository(Protocol):
    def get_all_by_invoice_id(self, invoice_id: int) -> list[InvoiceLine]:
        """
        Get all lines of the invoice in the order they were created

        Args:
            invoice_id: ID of the invoice

        Returns:
            List of invoice lines, empty if none found
        """
        ...

    def save(self, invoice_line: InvoiceLine) -> InvoiceLine:
        """
        Save new invoice line; a stored line cannot be changed, so an
        existing one is returned unchanged

        Args:
            invoice_line: InvoiceLine entity to save

        Returns:
            Saved invoice line entity
        """
        ...
