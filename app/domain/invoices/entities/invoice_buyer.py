from typing import Self

from app.domain.invoices.value_objects.party_address import PartyAddress


class InvoiceBuyer:
    """
    Represents the buyer of an invoice a snapshot of the customer's details at
    the time the invoice is created.

    Attributes:
        id: The invoice buyer ID.
        invoice_id: The ID of the invoice the buyer belongs to.
        name: The name of the buyer.
        registration_number: The company registration number, if any.
        vat_number: The VAT ID, if any.
        address: The address of the buyer.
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
        Creates the buyer of an invoice.

        Args:
            invoice_id: The ID of the invoice the buyer belongs to.
            name: The name of the buyer.
            registration_number: The company registration number, if any.
            vat_number: The VAT ID, if any.
            address: The address of the buyer.

        Returns:
            The newly created invoice buyer.
        """
        return cls(
            id=None,
            invoice_id=invoice_id,
            name=name,
            registration_number=registration_number,
            vat_number=vat_number,
            address=address,
        )
