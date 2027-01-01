from app.application.constants.use_case import UseCase
from app.application.dto.invoice.invoice import InvoiceDocumentOut
from app.application.exceptions.document import DocumentPrintError
from app.application.exceptions.invoice import InvoiceDocumentError
from app.application.ports.document_printer import DocumentPrinter
from app.application.security.authorize import authorize
from app.application.use_cases.invoices.retrieve_invoice import RetrieveInvoice
from app.domain.shared.constants.entity_type import EntityType


class RetrieveInvoiceDocument:

    def __init__(
        self,
        document_printer: DocumentPrinter,
        retrieve_invoice: RetrieveInvoice,
    ) -> None:
        """
        Initialize use-case

        Args:
            document_printer: Document printer
            retrieve_invoice: Retrieve invoice use-case
        """
        self.document_printer = document_printer
        self.retrieve_invoice = retrieve_invoice

    @authorize(EntityType.INVOICES, UseCase.INVOICES_RETRIEVE_DOCUMENT)
    def execute(self, user_id: int, number: int) -> InvoiceDocumentOut:
        """
        Retrieve the printable document of an invoice issued by the user.

        Args:
            user_id: User ID
            number: Invoice number

        Returns:
            The PDF document of the invoice

        Raises:
            InvoiceNotFoundError: If the user has no invoice of the number
            InvoiceDocumentError: If the document cannot be produced
        """
        invoice = self.retrieve_invoice.execute(user_id, number)

        # The invoice keeps the texts whole, the printed document has limits
        supplier, customer = (
            {
                "name": party.name[:100],
                "company_id": party.registration_number,
                "vat_id": party.vat_number,
                "address": {
                    "street": party.address.street[:100],
                    "city": party.address.city[:100],
                    "postal_code": party.address.postal_code,
                    "country": party.address.country[:50],
                },
            }
            for party in (invoice.supplier, invoice.buyer)
        )

        try:
            content = self.document_printer.print(
                "invoices/classic",
                {
                    "number": str(invoice.number),
                    "issue_date": invoice.issue_date.isoformat(),
                    "supplier": supplier,
                    "customer": customer,
                    "items": [
                        {
                            "description": line.description,
                            "quantity": str(line.quantity),
                            "unit": line.unit,
                            "unit_price": str(line.unit_price),
                            "vat_rate": str(line.vat_rate),
                            "total": str(line.total_incl_vat),
                        }
                        for line in invoice.lines
                    ],
                    "payments": {
                        "iban": invoice.payment_details.iban,
                        "amount_to_pay": str(invoice.amount_to_pay),
                        "currency": invoice.currency,
                        "variable_symbol": str(invoice.number),
                        "due_date": invoice.due_date.isoformat(),
                    },
                },
            )
        except DocumentPrintError as e:
            raise InvoiceDocumentError from e

        return InvoiceDocumentOut(
            filename=f"invoice-{invoice.number}.pdf",
            content=content,
        )
