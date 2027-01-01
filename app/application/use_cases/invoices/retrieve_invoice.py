from app.application.constants.use_case import UseCase
from app.application.dto.invoice.invoice import (
    InvoiceLineOut,
    InvoiceOut,
    InvoicePartyOut,
    PartyAddressOut,
    PaymentDetailsOut,
)
from app.application.exceptions.invoice import InvoiceNotFoundError
from app.application.security.authorize import authorize
from app.domain.invoices.repositories.invoice import InvoiceRepository
from app.domain.invoices.repositories.invoice_buyer import (
    InvoiceBuyerRepository,
)
from app.domain.invoices.repositories.invoice_line import (
    InvoiceLineRepository,
)
from app.domain.invoices.repositories.invoice_payment_details import (
    InvoicePaymentDetailsRepository,
)
from app.domain.invoices.repositories.invoice_supplier import (
    InvoiceSupplierRepository,
)
from app.domain.shared.constants.entity_type import EntityType


class RetrieveInvoice:

    def __init__(
        self,
        invoice_repository: InvoiceRepository,
        invoice_supplier_repository: InvoiceSupplierRepository,
        invoice_buyer_repository: InvoiceBuyerRepository,
        invoice_payment_details_repository: InvoicePaymentDetailsRepository,
        invoice_line_repository: InvoiceLineRepository,
    ) -> None:
        """
        Initialize use-case

        Args:
            invoice_repository: Invoice repository
            invoice_supplier_repository: Invoice supplier repository
            invoice_buyer_repository: Invoice buyer repository
            invoice_payment_details_repository: Invoice payment details
                repository
            invoice_line_repository: Invoice line repository
        """
        self.invoice_repository = invoice_repository
        self.invoice_supplier_repository = invoice_supplier_repository
        self.invoice_buyer_repository = invoice_buyer_repository
        self.invoice_payment_details_repository = (
            invoice_payment_details_repository
        )
        self.invoice_line_repository = invoice_line_repository

    @authorize(EntityType.INVOICES, UseCase.INVOICES_RETRIEVE)
    def execute(self, user_id: int, number: int) -> InvoiceOut:
        """
        Retrieve an invoice issued by the user; an invoice of another user is
        never found, as the number is looked up among the user's invoices

        Args:
            user_id: User ID
            number: Invoice number

        Returns:
            The invoice data with its lines and amounts

        Raises:
            InvoiceNotFoundError: If the user has no invoice of the number
        """
        invoice = self.invoice_repository.get_by_number(user_id, number)

        if invoice is None:
            raise InvoiceNotFoundError("Invoice does not exist")

        lines = self.invoice_line_repository.get_all_by_invoice_id(invoice.id)
        supplier, buyer = (
            InvoicePartyOut(
                name=party.name,
                registration_number=party.registration_number,
                vat_number=party.vat_number,
                address=PartyAddressOut(
                    street=party.address.street,
                    city=party.address.city,
                    postal_code=party.address.postal_code,
                    country=party.address.country,
                ),
            )
            for party in (
                self.invoice_supplier_repository.get(invoice.id),
                self.invoice_buyer_repository.get(invoice.id),
            )
        )
        payment_details = self.invoice_payment_details_repository.get(
            invoice.id
        )

        return InvoiceOut(
            number=invoice.number,
            customer_id=invoice.customer_id,
            issue_date=invoice.issue_date,
            send_date=invoice.send_date,
            due_date=invoice.due_date,
            currency=invoice.currency,
            supplier=supplier,
            buyer=buyer,
            payment_details=PaymentDetailsOut(
                bank_name=payment_details.bank_name,
                account_prefix=payment_details.account_prefix,
                account_number=payment_details.account_number,
                bank_code=payment_details.bank_code,
                iban=payment_details.iban,
            ),
            lines=[
                InvoiceLineOut(
                    description=line.description,
                    quantity=line.quantity,
                    unit=line.unit,
                    unit_price=line.unit_price,
                    vat_rate=line.vat_rate,
                    total_excl_vat=line.total_excl_vat,
                    vat_amount=line.vat_amount,
                    total_incl_vat=line.total_incl_vat,
                )
                for line in lines
            ],
            total_excl_vat=invoice.total_excl_vat,
            total_vat=invoice.total_vat,
            amount_to_pay=invoice.amount_to_pay,
        )
