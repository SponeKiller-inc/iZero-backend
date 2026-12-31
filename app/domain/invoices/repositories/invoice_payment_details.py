from typing import Protocol

from app.domain.invoices.entities.invoice_payment_details import (
    InvoicePaymentDetails,
)


class InvoicePaymentDetailsRepository(Protocol):
    def get(self, invoice_id: int) -> InvoicePaymentDetails | None:
        """
        Get the payment details of the invoice

        Args:
            invoice_id: ID of the invoice

        Returns:
            InvoicePaymentDetails entity if found, else None
        """
        ...

    def save(
        self,
        invoice_payment_details: InvoicePaymentDetails,
    ) -> InvoicePaymentDetails:
        """
        Save new invoice payment details; stored ones cannot be changed, so
        existing ones are returned unchanged

        Args:
            invoice_payment_details: InvoicePaymentDetails entity to save

        Returns:
            Saved InvoicePaymentDetails entity
        """
        ...
