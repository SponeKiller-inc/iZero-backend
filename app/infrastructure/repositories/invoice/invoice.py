from sqlalchemy import func

from app.domain.invoices.entities.invoice import Invoice
from app.infrastructure.models.invoice.invoices import InvoiceModel
from app.infrastructure.repositories.base import BaseAlchemyRepository


class AlchemyInvoiceRepository(BaseAlchemyRepository):
    def get_by_number(self, user_id: int, number: int) -> Invoice | None:
        """
        Get invoice by its number among the invoices issued by the user

        Args:
            user_id: ID of the issuing user
            number: Invoice number

        Returns:
            Invoice entity if found, else None
        """

        invoice_model = (
            self.db
                .query(InvoiceModel)
                .filter(
                    InvoiceModel.user_id == user_id,
                    InvoiceModel.number == number,
                )
                .first()
        )

        if invoice_model is None:
            return None

        return self._to_entity(invoice_model)

    def get_all_by_user_id(self, user_id: int) -> list[Invoice]:
        """
        Get all invoices issued by the user, newest first

        Args:
            user_id: ID of the issuing user

        Returns:
            List of invoices, empty if none found
        """

        return [
            self._to_entity(invoice_model)
            for invoice_model in (
                self.db
                    .query(InvoiceModel)
                    .filter(InvoiceModel.user_id == user_id)
                    .order_by(InvoiceModel.id.desc())
                    .all()
            )
        ]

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

        return [
            self._to_entity(invoice_model)
            for invoice_model in (
                self.db
                    .query(InvoiceModel)
                    .filter(
                        InvoiceModel.user_id == user_id,
                        InvoiceModel.customer_id == customer_id,
                    )
                    .order_by(InvoiceModel.id.desc())
                    .all()
            )
        ]

    def get_last_number(self, user_id: int) -> int | None:
        """
        Get the highest invoice number among the invoices issued by the user

        Args:
            user_id: ID of the issuing user

        Returns:
            The highest invoice number, None if the user has no invoice
        """

        return (
            self.db
                .query(func.max(InvoiceModel.number))
                .filter(InvoiceModel.user_id == user_id)
                .scalar()
        )

    def save(self, invoice: Invoice) -> Invoice:
        """
        Save new or existing invoice

        Args:
            invoice: Invoice entity to save

        Returns:
            Saved invoice entity
        """

        if invoice.id is None:
            return self._insert(invoice)
        else:
            return self._update(invoice)

    def _insert(self, invoice: Invoice) -> Invoice:
        invoice_model = InvoiceModel(
            user_id=invoice.user_id,
            customer_id=invoice.customer_id,
            number=invoice.number,
            issue_date=invoice.issue_date,
            send_date=invoice.send_date,
            due_date=invoice.due_date,
            currency=invoice.currency,
            total_excl_vat=invoice.total_excl_vat,
            total_vat=invoice.total_vat,
            amount_to_pay=invoice.amount_to_pay,
        )
        self.db.add(invoice_model)
        self.db.flush()
        self.db.refresh(invoice_model)

        return self._to_entity(invoice_model)

    def _update(self, invoice: Invoice) -> Invoice:
        invoice_model = (
            self.db
                .query(InvoiceModel)
                .filter(InvoiceModel.id == invoice.id)
                .first()
        )

        # The totals are the only fields the entity can change
        invoice_model.total_excl_vat = invoice.total_excl_vat
        invoice_model.total_vat = invoice.total_vat
        invoice_model.amount_to_pay = invoice.amount_to_pay

        self.db.flush()
        self.db.refresh(invoice_model)

        return self._to_entity(invoice_model)

    @staticmethod
    def _to_entity(invoice_model: InvoiceModel) -> Invoice:
        return Invoice(
            id=invoice_model.id,
            user_id=invoice_model.user_id,
            customer_id=invoice_model.customer_id,
            number=invoice_model.number,
            issue_date=invoice_model.issue_date,
            send_date=invoice_model.send_date,
            due_date=invoice_model.due_date,
            currency=invoice_model.currency,
            total_excl_vat=invoice_model.total_excl_vat,
            total_vat=invoice_model.total_vat,
            amount_to_pay=invoice_model.amount_to_pay,
        )
