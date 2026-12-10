from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.database.base import Base


class CustomerBankAccountModel(Base):
    __tablename__ = "customer_bank_accounts"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    # A customer can currently have only one bank account
    customer_id: Mapped[int] = mapped_column(
        ForeignKey("customers.id", ondelete="CASCADE"),
        unique=True,
    )
    bank_account_id: Mapped[int] = mapped_column(
        ForeignKey("bank_accounts.id"),
    )
