from typing import Self

from app.domain.invoices.value_objects.party_address import PartyAddress


class InvoiceSupplier:
    """
    Represents the supplier of an invoice; a snapshot of the issuing user's
    details at the time the invoice is created.

    Attributes:
        id: The invoice supplier ID.
        invoice_id: The ID of the invoice the supplier belongs to.
        name: The name of the supplier.
        registration_number: The company registration number, if any.
        vat_number: The VAT ID, if any.
        address: The address of the supplier.
    """

    def __init__(
        self,
        id: int | None,
        invoice_id: int,
        name: str,
        registration_number: str | None,
        vat_number: str | None,
        address: PartyAddress,
    ):
        self.id = id
        self.invoice_id = invoice_id
        self.name = name
        self.registration_number = registration_number
        self.vat_number = vat_number
        self.address = address

    @classmethod
    def create(
        cls,
        invoice_id: int,
        name: str,
        registration_number: str | None,
        vat_number: str | None,
        address: PartyAddress,
    ) -> Self:
        """
        Creates the supplier of an invoice.

        Args:
            invoice_id: The ID of the invoice the supplier belongs to.
            name: The name of the supplier.
            registration_number: The company registration number, if any.
            vat_number: The VAT ID, if any.
            address: The address of the supplier.

        Returns:
            The newly created invoice supplier.
        """
        return cls(
            id=None,
            invoice_id=invoice_id,
            name=name,
            registration_number=registration_number,
            vat_number=vat_number,
            address=address,
        )
