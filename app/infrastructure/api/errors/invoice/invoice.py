from fastapi import status

from app.application.exceptions.base import ApplicationError
from app.application.exceptions.invoice import (
    InvoiceDocumentError,
    InvoiceNotFoundError,
    InvoiceSupplierIncompleteError,
    InvoiceValidationError,
)
from app.infrastructure.api.schemas.message_id import MessageId

INVOICE_ERRORS: dict[type[ApplicationError], tuple[MessageId, int]] = {
    InvoiceDocumentError: (
        MessageId.INVOICE_DOCUMENT_FAILED,
        status.HTTP_502_BAD_GATEWAY,
    ),
    InvoiceNotFoundError: (
        MessageId.INVOICE_NOT_FOUND,
        status.HTTP_404_NOT_FOUND,
    ),
    InvoiceSupplierIncompleteError: (
        MessageId.INVOICE_SUPPLIER_INCOMPLETE,
        status.HTTP_409_CONFLICT,
    ),
    InvoiceValidationError: (
        MessageId.INVOICE_VALIDATION_FAILED,
        status.HTTP_400_BAD_REQUEST,
    ),
}
