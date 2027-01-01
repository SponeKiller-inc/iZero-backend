from fastapi import APIRouter, Depends, status

from app.application.dto.user.user_customer import UserCustomerIn
from app.application.use_cases.invoices.retrieve_customer_invoices import (
    RetrieveCustomerInvoices,
)
from app.infrastructure.api.dependency.user.customers.invoice import (
    get_retrieve_customer_invoices,
)
from app.infrastructure.api.schemas.base import ResponseContainer
from app.infrastructure.api.schemas.invoice.invoice import (
    InvoiceSummarySchemaOut,
)

router = APIRouter(tags=["user-customer-invoice"])


@router.get(
    "/customers/{customer_id}/invoices",
    response_model=ResponseContainer[list[InvoiceSummarySchemaOut]],
    status_code=status.HTTP_200_OK,
)
async def get_customer_invoices(
    user_id: int,
    customer_id: int,
    retrieve_customer_invoices: RetrieveCustomerInvoices = Depends(
        get_retrieve_customer_invoices
    ),
):
    invoices = retrieve_customer_invoices.execute(
        UserCustomerIn(user_id=user_id, customer_id=customer_id)
    )

    return ResponseContainer(data=invoices)
