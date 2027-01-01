from fastapi import APIRouter, Depends, Response, status

from app.application.dto.invoice.create_invoice import (
    CreateInvoiceIn,
    InvoiceLineIn,
)
from app.application.use_cases.invoices.create_invoice import CreateInvoice
from app.application.use_cases.invoices.retrieve_invoice import RetrieveInvoice
from app.application.use_cases.invoices.retrieve_invoice_document import (
    RetrieveInvoiceDocument,
)
from app.application.use_cases.invoices.retrieve_user_invoices import (
    RetrieveUserInvoices,
)
from app.infrastructure.api.dependency.invoice.invoice import (
    get_create_invoice,
    get_retrieve_invoice,
    get_retrieve_invoice_document,
)
from app.infrastructure.api.dependency.user.invoice import (
    get_retrieve_user_invoices,
)
from app.infrastructure.api.schemas.base import ResponseContainer
from app.infrastructure.api.schemas.invoice.invoice import (
    InvoiceNumberSchemaOut,
    InvoiceSchemaIn,
    InvoiceSchemaOut,
    InvoiceSummarySchemaOut,
)

router = APIRouter(tags=["user-invoice"])


@router.post(
    "/{user_id}/invoices",
    response_model=ResponseContainer[InvoiceNumberSchemaOut],
    status_code=status.HTTP_201_CREATED,
)
def create_invoice(
    user_id: int,
    invoice: InvoiceSchemaIn,
    create_invoice: CreateInvoice = Depends(get_create_invoice),
):
    dto = CreateInvoiceIn(
        user_id=user_id,
        customer_id=invoice.customer_id,
        currency_id=invoice.currency_id,
        issue_date=invoice.issue_date,
        due_date=invoice.due_date,
        lines=[
            InvoiceLineIn(
                description=line.description,
                quantity=line.quantity,
                unit=line.unit,
                unit_price=line.unit_price,
                vat_rate_id=line.vat_rate_id,
            )
            for line in invoice.lines
        ],
    )

    created = create_invoice.execute(dto)

    return ResponseContainer(data=created)


@router.get(
    "/{user_id}/invoices",
    response_model=ResponseContainer[list[InvoiceSummarySchemaOut]],
    status_code=status.HTTP_200_OK,
)
async def get_user_invoices(
    user_id: int,
    retrieve_user_invoices: RetrieveUserInvoices = Depends(
        get_retrieve_user_invoices
    ),
):
    invoices = retrieve_user_invoices.execute(user_id)

    return ResponseContainer(data=invoices)


@router.get(
    "/{user_id}/invoices/{number}",
    response_model=ResponseContainer[InvoiceSchemaOut],
    status_code=status.HTTP_200_OK,
)
async def get_invoice(
    user_id: int,
    number: int,
    retrieve_invoice: RetrieveInvoice = Depends(get_retrieve_invoice),
):
    invoice = retrieve_invoice.execute(user_id, number)

    return ResponseContainer(data=invoice)


@router.get(
    "/{user_id}/invoices/{number}/document",
    response_class=Response,
    responses={status.HTTP_200_OK: {"content": {"application/pdf": {}}}},
    status_code=status.HTTP_200_OK,
)
def get_invoice_document(
    user_id: int,
    number: int,
    retrieve_invoice_document: RetrieveInvoiceDocument = Depends(
        get_retrieve_invoice_document
    ),
):
    document = retrieve_invoice_document.execute(user_id, number)

    return Response(
        content=document.content,
        media_type="application/pdf",
        headers={
            "Content-Disposition": f'inline; filename="{document.filename}"',
        },
    )
