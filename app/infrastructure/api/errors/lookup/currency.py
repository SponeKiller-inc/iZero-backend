from fastapi import status

from app.application.exceptions.base import ApplicationError
from app.application.exceptions.invoice import CurrencyNotFoundError
from app.infrastructure.api.schemas.message_id import MessageId

CURRENCY_ERRORS: dict[type[ApplicationError], tuple[MessageId, int]] = {
    CurrencyNotFoundError: (
        MessageId.CURRENCY_NOT_FOUND,
        status.HTTP_404_NOT_FOUND,
    ),
}
