from fastapi import status

from app.application.exceptions.base import ApplicationError
from app.application.exceptions.customer import (
    CustomerBankAccountAlreadyExistsError,
    CustomerBankAccountNotFoundError,
    CustomerInactiveError,
    CustomerNotFoundError,
    CustomerPersonAlreadyExistsError,
    CustomerPersonNotFoundError,
)
from app.infrastructure.api.schemas.message_id import MessageId

CUSTOMER_ERRORS: dict[type[ApplicationError], tuple[MessageId, int]] = {
    CustomerBankAccountAlreadyExistsError: (
        MessageId.CUSTOMER_BANK_ACCOUNT_ALREADY_EXISTS,
        status.HTTP_409_CONFLICT,
    ),
    CustomerBankAccountNotFoundError: (
        MessageId.CUSTOMER_BANK_ACCOUNT_NOT_FOUND,
        status.HTTP_404_NOT_FOUND,
    ),
    CustomerInactiveError: (
        MessageId.CUSTOMER_INACTIVE,
        status.HTTP_409_CONFLICT,
    ),
    CustomerNotFoundError: (
        MessageId.CUSTOMER_NOT_FOUND,
        status.HTTP_404_NOT_FOUND,
    ),
    CustomerPersonAlreadyExistsError: (
        MessageId.CUSTOMER_PERSON_ALREADY_EXISTS,
        status.HTTP_409_CONFLICT,
    ),
    CustomerPersonNotFoundError: (
        MessageId.CUSTOMER_PERSON_NOT_FOUND,
        status.HTTP_404_NOT_FOUND,
    ),
}
