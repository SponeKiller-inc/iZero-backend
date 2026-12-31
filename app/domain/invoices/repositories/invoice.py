from typing import Protocol

from app.domain.invoices.entities.invoice import Invoice


class InvoiceRepository(Protocol):
    def get_by_number(self, user_id: int, number: int) -> Invoice | None:
        """
        Get invoice by its number among the invoices issued by the user

        Args:
            user_id: ID of the issuing user
            number: Invoice number

        Returns:
            Invoice entity if found, else None
        """
        ...

    def get_all_by_user_id(self, user_id: int) -> list[Invoice]:
        """
        Get all invoices issued by the user, newest first

        Args:
            user_id: ID of the issuing user

        Returns:
            List of invoices, empty if none found
        """
        ...

    def get_all_by_customer_id(
        self,
        user_id: int,
        customer_id: int,
    ) -> list[Invoice]:
        """
        Get all invoices issued by the user to the customer, newest first

        Args:
            user_id: ID of the issuing user
            customer_id: ID of the customer

        Returns:
            List of invoices, empty if none found
        """
        ...

    def get_last_number(self, user_id: int) -> int | None:
        """
        Get the highest invoice number among the invoices issued by the user

        Args:
            user_id: ID of the issuing user

        Returns:
            The highest invoice number, None if the user has no invoice
        """
        ...

    def save(self, invoice: Invoice) -> Invoice:
        """
        Save new or existing invoice

        Args:
            invoice: Invoice entity to save

        Returns:
            Saved invoice entity

        Raises:
            InvoiceNumberTakenError: If the user already has an invoice of
                the number
        """
        ...
