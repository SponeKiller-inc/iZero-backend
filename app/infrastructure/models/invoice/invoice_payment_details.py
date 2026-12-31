from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.database.base import Base


class InvoicePaymentDetailsModel(Base):
    __tablename__ = "invoice_payment_details"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    invoice_id: Mapped[int] = mapped_column(
        ForeignKey("invoices.id", ondelete="CASCADE"),
        unique=True,
    )
    bank_name: Mapped[str] = mapped_column(String(100))
    account_prefix: Mapped[str] = mapped_column(String(6))
    account_number: Mapped[str] = mapped_column(String(10))
    bank_code: Mapped[str] = mapped_column(String(4))
    iban: Mapped[str] = mapped_column(String(34))
