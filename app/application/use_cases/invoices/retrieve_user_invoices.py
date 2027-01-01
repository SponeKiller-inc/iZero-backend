from app.application.constants.use_case import UseCase
from app.application.dto.invoice.invoice import InvoiceSummaryOut
from app.application.security.authorize import authorize
from app.domain.invoices.repositories.invoice import InvoiceRepository
from app.domain.shared.constants.entity_type import EntityType


class RetrieveUserInvoices:

    def __init__(self, invoice_repository: InvoiceRepository) -> None:
        """
        Initialize use-case

        Args:
            invoice_repository: Invoice repository
        """
        self.invoice_repository = invoice_repository

    @authorize(EntityType.INVOICES, UseCase.INVOICES_RETRIEVE_USER_INVOICES)
    def execute(self, user_id: int) -> list[InvoiceSummaryOut]:
        """
        Retrieve all invoices issued by the user, newest first

        Args:
            user_id: User ID

        Returns:
            List of invoices, empty if the user has issued none
        """
        return [
            InvoiceSummaryOut(
                number=invoice.number,
                issue_date=invoice.issue_date,
                due_date=invoice.due_date,
            )
            for invoice in self.invoice_repository.get_all_by_user_id(user_id)
        ]
