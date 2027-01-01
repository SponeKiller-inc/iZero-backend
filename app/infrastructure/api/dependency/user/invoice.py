from fastapi import Depends
from sqlalchemy.orm import Session

from app.application.use_cases.invoices.retrieve_user_invoices import (
    RetrieveUserInvoices,
)
from app.infrastructure.database.session import get_db
from app.infrastructure.repositories.invoice.invoice import (
    AlchemyInvoiceRepository,
)


def get_retrieve_user_invoices(
    db: Session = Depends(get_db),
) -> RetrieveUserInvoices:
    return RetrieveUserInvoices(AlchemyInvoiceRepository(db))
