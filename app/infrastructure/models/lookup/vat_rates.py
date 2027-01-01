from decimal import Decimal

from sqlalchemy import Numeric
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.database.base import Base


class VatRateModel(Base):
    __tablename__ = "vat_rates"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    rate: Mapped[Decimal] = mapped_column(Numeric(5, 2), unique=True)
