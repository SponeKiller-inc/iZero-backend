from app.domain.invoices.entities.invoice_payment_details import (
    InvoicePaymentDetails,
)
from app.infrastructure.models.invoice.invoice_payment_details import (
    InvoicePaymentDetailsModel,
)
from app.infrastructure.repositories.base import BaseAlchemyRepository


class AlchemyInvoicePaymentDetailsRepository(BaseAlchemyRepository):
    def get(self, invoice_id: int) -> InvoicePaymentDetails | None:
        """
        Get the payment details of the invoice

        Args:
            invoice_id: ID of the invoice

        Returns:
            InvoicePaymentDetails entity if found, else None
        """

        payment_details_model = (
            self.db
                .query(InvoicePaymentDetailsModel)
                .filter(InvoicePaymentDetailsModel.invoice_id == invoice_id)
                .first()
        )

        if payment_details_model is None:
            return None

        return self._to_entity(payment_details_model)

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

        if invoice_payment_details.id is None:
            return self._insert(invoice_payment_details)

        return invoice_payment_details

    def _insert(
        self,
        invoice_payment_details: InvoicePaymentDetails,
    ) -> InvoicePaymentDetails:
        payment_details_model = InvoicePaymentDetailsModel(
            invoice_id=invoice_payment_details.invoice_id,
            bank_name=invoice_payment_details.bank_name,
            account_prefix=invoice_payment_details.account_prefix,
            account_number=invoice_payment_details.account_number,
            bank_code=invoice_payment_details.bank_code,
            iban=invoice_payment_details.iban,
        )
        self.db.add(payment_details_model)
        self.db.flush()
        self.db.refresh(payment_details_model)

        return self._to_entity(payment_details_model)

    @staticmethod
    def _to_entity(
        payment_details_model: InvoicePaymentDetailsModel,
    ) -> InvoicePaymentDetails:
        return InvoicePaymentDetails(
            id=payment_details_model.id,
            invoice_id=payment_details_model.invoice_id,
            bank_name=payment_details_model.bank_name,
            account_prefix=payment_details_model.account_prefix,
            account_number=payment_details_model.account_number,
            bank_code=payment_details_model.bank_code,
            iban=payment_details_model.iban,
        )
