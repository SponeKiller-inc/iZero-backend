from app.domain.invoices.entities.invoice_line import InvoiceLine
from app.infrastructure.models.invoice.invoice_lines import InvoiceLineModel
from app.infrastructure.repositories.base import BaseAlchemyRepository


class AlchemyInvoiceLineRepository(BaseAlchemyRepository):
    def get_all_by_invoice_id(self, invoice_id: int) -> list[InvoiceLine]:
        """
        Get all lines of the invoice in the order they were created

        Args:
            invoice_id: ID of the invoice

        Returns:
            List of invoice lines, empty if none found
        """

        return [
            self._to_entity(invoice_line_model)
            for invoice_line_model in (
                self.db
                    .query(InvoiceLineModel)
                    .filter(InvoiceLineModel.invoice_id == invoice_id)
                    .order_by(InvoiceLineModel.id)
                    .all()
            )
        ]

    def save(self, invoice_line: InvoiceLine) -> InvoiceLine:
        """
        Save new invoice line; a stored line cannot be changed, so an
        existing one is returned unchanged

        Args:
            invoice_line: InvoiceLine entity to save

        Returns:
            Saved invoice line entity
        """

        if invoice_line.id is None:
            return self._insert(invoice_line)

        return invoice_line

    def _insert(self, invoice_line: InvoiceLine) -> InvoiceLine:
        invoice_line_model = InvoiceLineModel(
            invoice_id=invoice_line.invoice_id,
            description=invoice_line.description,
            quantity=invoice_line.quantity,
            unit=invoice_line.unit,
            unit_price=invoice_line.unit_price,
            vat_rate=invoice_line.vat_rate,
            total_excl_vat=invoice_line.total_excl_vat,
            vat_amount=invoice_line.vat_amount,
            total_incl_vat=invoice_line.total_incl_vat,
        )
        self.db.add(invoice_line_model)
        self.db.flush()
        self.db.refresh(invoice_line_model)

        return self._to_entity(invoice_line_model)

    @staticmethod
    def _to_entity(invoice_line_model: InvoiceLineModel) -> InvoiceLine:
        return InvoiceLine(
            id=invoice_line_model.id,
            invoice_id=invoice_line_model.invoice_id,
            description=invoice_line_model.description,
            quantity=invoice_line_model.quantity,
            unit=invoice_line_model.unit,
            unit_price=invoice_line_model.unit_price,
            vat_rate=invoice_line_model.vat_rate,
            total_excl_vat=invoice_line_model.total_excl_vat,
            vat_amount=invoice_line_model.vat_amount,
            total_incl_vat=invoice_line_model.total_incl_vat,
        )
