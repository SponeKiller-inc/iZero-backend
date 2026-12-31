from fastapi import Depends
from sqlalchemy.orm import Session

from app.application.use_cases.invoices.retrieve_customer_invoices import (
    RetrieveCustomerInvoices,
)
from app.application.use_cases.users.verify_user_customer import (
    VerifyUserCustomer,
)
from app.infrastructure.database.session import get_db
from app.infrastructure.repositories.invoice.invoice import (
    AlchemyInvoiceRepository,
)
from app.infrastructure.repositories.user.user_customer import (
    AlchemyUserCustomerRepository,
)


def get_retrieve_customer_invoices(
    db: Session = Depends(get_db),
) -> RetrieveCustomerInvoices:
    return RetrieveCustomerInvoices(
        AlchemyInvoiceRepository(db),
        VerifyUserCustomer(AlchemyUserCustomerRepository(db)),
    )
