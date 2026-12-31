from app.application.constants.use_case import UseCase
from app.application.dto.invoice.invoice import InvoiceSummaryOut
from app.application.dto.user.user_customer import UserCustomerIn
from app.application.security.authorize import authorize
from app.application.use_cases.users.verify_user_customer import (
    VerifyUserCustomer,
)
from app.domain.invoices.repositories.invoice import InvoiceRepository
from app.domain.shared.constants.entity_type import EntityType


class RetrieveCustomerInvoices:

    def __init__(
        self,
        invoice_repository: InvoiceRepository,
        verify_user_customer: VerifyUserCustomer,
    ) -> None:
        """
        Initialize use-case

        Args:
            invoice_repository: Invoice repository
            verify_user_customer: Verify user customer use-case
        """
        self.invoice_repository = invoice_repository
        self.verify_user_customer = verify_user_customer

    @authorize(
        EntityType.INVOICES,
        UseCase.INVOICES_RETRIEVE_CUSTOMER_INVOICES,
    )
    def execute(self, dto: UserCustomerIn) -> list[InvoiceSummaryOut]:
        """
        Retrieve all invoices issued by the user to their customer, newest
        first

        Args:
            dto: DTO carrying user id and customer id

        Returns:
            List of invoices, empty if the customer has none

        Raises:
            UserCustomerNotFoundError: If the customer is not assigned to the
                user
        """
        self.verify_user_customer.execute(dto)

        return [
            InvoiceSummaryOut(
                number=invoice.number,
                issue_date=invoice.issue_date,
                due_date=invoice.due_date,
            )
            for invoice in self.invoice_repository.get_all_by_customer_id(
                dto.user_id,
                dto.customer_id,
            )
        ]
