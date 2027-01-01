from fastapi import status

from app.application.exceptions.base import ApplicationError
from app.application.exceptions.invoice import VatRateNotFoundError
from app.infrastructure.api.schemas.message_id import MessageId

VAT_RATE_ERRORS: dict[type[ApplicationError], tuple[MessageId, int]] = {
    VatRateNotFoundError: (
        MessageId.VAT_RATE_NOT_FOUND,
        status.HTTP_404_NOT_FOUND,
    ),
}
